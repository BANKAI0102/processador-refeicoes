"""
Processador de Refeições - Versão Web (Flask)
Deploy: GitHub + Render
"""

import os
import io
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, time, timedelta
from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Alignment, Border, Side, Font

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create upload folder if not exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ============================================================
# PALETA DE CORES (mesma do desktop)
# ============================================================
BG_WINDOW    = "#16181d"
BG_TITLEBAR  = "#1e2128"
BG_CARD      = "#1e2128"
BG_CARD2     = "#22252e"
BG_CONSOLE   = "#0f1117"
BG_INPUT     = "#2a2d38"
BG_BTN       = "#3d8b5f"
BG_BTN_HOV   = "#4aa872"

FG_PRIMARY   = "#e8eaf0"
FG_SECONDARY = "#8b90a0"
FG_DIM       = "#4a5060"
FG_GREEN     = "#4ade80"
FG_GREEN2    = "#3d8b5f"
FG_BLUE      = "#60a5fa"
FG_RED       = "#f87171"
FG_YELLOW    = "#fbbf24"
FG_PURPLE    = "#a78bfa"

BORDER_SUBTLE  = "#252830"
BORDER_ACTIVE  = "#3d8b5f"
ACCENT         = "#4ade80"

# ============================================================
# LÓGICA DE CLASSIFICAÇÃO DE REFEIÇÕES
# ============================================================

def classificar_refeicao(h):
    """Classifica horário em tipo de refeição."""
    if pd.isna(h) or h == "00:00:00" or h == "":
        return "SEM REGISTRO"
    try:
        if isinstance(h, str):
            partes = h.split(':')
            horas = int(partes[0])
            minutos = int(partes[1]) if len(partes) > 1 else 0
            t = time(horas, minutos, 0)
        else:
            t = h
    except:
        return "SEM REGISTRO"

    refeicoes = {
        "DESJEJUM":                    (time(6, 45),  time(5, 0),   time(8, 30)),
        "ALMOÇO":                      (time(11, 50), time(10, 0),  time(13, 40)),
        "LANCHE DA SAÍDA 1 E 2":       (time(16, 30), time(15, 0),  time(18, 0)),
        "JANTAR":                      (time(19, 55), time(18, 50), time(21, 0)),
        "LANCHE SAÍDA SEGUNDA TURNO":  (time(1, 30),  time(1, 0),   time(2, 0)),
    }

    for nome, (centro, inicio, fim) in refeicoes.items():
        if inicio <= t <= fim:
            return nome

    def minutos_ate_horario(hora_atual, hora_centro):
        ma = hora_atual.hour * 60 + hora_atual.minute
        mc = hora_centro.hour * 60 + hora_centro.minute
        d = mc - ma
        if d < -720: d += 1440
        elif d > 720: d -= 1440
        return abs(d)

    return min(refeicoes.items(), key=lambda x: minutos_ate_horario(t, x[1][0]))[0]


def detectar_alertas(df, nome_empresa):
    """Detecta alertas nos dados."""
    alertas = []

    sem_nome = df[df['Nome'].isna() | (df['Nome'] == '') | (df['Nome'] == 'nan')]
    for idx, row in sem_nome.iterrows():
        alertas.append({'Empresa': nome_empresa, 'Tipo': 'SEM NOME',
                        'Data': row['Data Acesso'], 'Hora': row['Hora Acesso'],
                        'Nome': 'NÃO IDENTIFICADO', 'Detalhes': 'Registro sem nome'})

    df_valido = df[df['Nome'].notna() & (df['Nome'] != '') & (df['Nome'] != 'nan')].copy()

    for idx, row in df_valido.iterrows():
        hora = row['Hora Acesso']
        if hora and hora != "00:00:00":
            try:
                h = int(hora.split(':')[0])
                if h < 1 or (h > 2 and h < 5) or h > 21:
                    alertas.append({'Empresa': nome_empresa, 'Tipo': 'HORÁRIO ATÍPICO',
                                    'Data': row['Data Acesso'], 'Hora': hora,
                                    'Nome': row['Nome'], 'Detalhes': f'Horário fora dos padrões: {hora}'})
            except:
                pass

    df_valido['Data_Str'] = pd.to_datetime(df_valido['Data Acesso']).dt.strftime('%Y-%m-%d')
    duplicatas = df_valido[df_valido.duplicated(subset=['Nome', 'Data_Str', 'TIPO DE REFEICAO'], keep=False)]
    for nome in duplicatas['Nome'].unique():
        dup = duplicatas[duplicatas['Nome'] == nome]
        for (data, ref), grupo in dup.groupby(['Data_Str', 'TIPO DE REFEICAO']):
            if len(grupo) > 1:
                alertas.append({'Empresa': nome_empresa, 'Tipo': 'DUPLICATA',
                                'Data': data, 'Hora': ', '.join(grupo['Hora Acesso'].astype(str).tolist()),
                                'Nome': nome, 'Detalhes': f'{len(grupo)} registros para {ref}'})

    df_valido = df_valido.sort_values(['Nome', 'Data Acesso', 'Hora Acesso'])
    for nome in df_valido['Nome'].unique():
        pessoa_df = df_valido[df_valido['Nome'] == nome].copy()
        pessoa_df['Datetime'] = pd.to_datetime(
            pessoa_df['Data Acesso'].astype(str) + ' ' + pessoa_df['Hora Acesso'].astype(str))
        for i in range(len(pessoa_df) - 1):
            atual   = pessoa_df.iloc[i]
            proxima = pessoa_df.iloc[i + 1]
            try:
                diff = (proxima['Datetime'] - atual['Datetime']).total_seconds() / 60
                if 0 < diff < 60:
                    alertas.append({'Empresa': nome_empresa, 'Tipo': 'INTERVALO CURTO',
                                    'Data': atual['Data Acesso'],
                                    'Hora': f"{atual['Hora Acesso']} → {proxima['Hora Acesso']}",
                                    'Nome': nome, 'Detalhes': f'Intervalo de {int(diff)} min entre refeições'})
            except:
                pass

    return pd.DataFrame(alertas) if alertas else pd.DataFrame()


def gerar_estatisticas_individuais(df, nome_empresa):
    """Gera estatísticas individuais."""
    df_valido = df[df['Nome'].notna() & (df['Nome'] != '') & (df['Nome'] != 'nan')].copy()
    if len(df_valido) == 0:
        return pd.DataFrame()
    est = df_valido.groupby(['Nome', 'TIPO DE REFEICAO']).size().reset_index(name='Utilizações')
    piv = est.pivot(index='Nome', columns='TIPO DE REFEICAO', values='Utilizações').fillna(0).astype(int)
    piv['TOTAL'] = piv.sum(axis=1)
    piv = piv.sort_values('TOTAL', ascending=False)
    piv.insert(0, 'Empresa', nome_empresa)
    return piv


def processar_xlsx(arquivo_bytes, nome_empresa):
    """Processa arquivo Excel (.xlsx) diretamente dos bytes."""
    try:
        # Ler o arquivo Excel diretamente
        df = pd.read_excel(io.BytesIO(arquivo_bytes))

        if len(df) == 0:
            return None, None, None, "Nenhum dado encontrado"

        # Verificar colunas necessárias
        for col in ['Data Acesso', 'Hora Acesso', 'Nome']:
            if col not in df.columns:
                return None, None, None, f"Coluna faltante: {col}"

        # Converter datas
        try:
            df['Data Acesso'] = pd.to_datetime(df['Data Acesso'])
        except:
            pass

        # Converter horas
        def conv_hora(v):
            try:
                if pd.isna(v): return "00:00:00"
                if isinstance(v, str):
                    return v
                hd = float(v) * 24
                h = int(hd); m = int((hd - h) * 60); s = int(((hd - h) * 60 - m) * 60)
                return f"{h:02d}:{m:02d}:{s:02d}"
            except:
                return "00:00:00"

        df['Hora Acesso'] = df['Hora Acesso'].apply(conv_hora)
        df['Nome'] = df['Nome'].astype(str)
        df['TIPO DE REFEICAO'] = df['Hora Acesso'].apply(classificar_refeicao)

        # Gerar alertas
        alertas = detectar_alertas(df, nome_empresa)
        estatisticas = gerar_estatisticas_individuais(df, nome_empresa)

        # Criar pivot
        df['Data_Str'] = df['Data Acesso'].dt.strftime('%d/%m/%Y')
        pivot = df.pivot_table(index='TIPO DE REFEICAO', columns='Data_Str',
                               values='Nome', aggfunc='count', fill_value=0)

        piv_sem_zero = pivot.copy().astype(float)
        piv_sem_zero[piv_sem_zero == 0] = np.nan
        pivot['MÉDIA SEMANAL'] = piv_sem_zero.mean(axis=1).round(0).astype(int)

        ordem = ["DESJEJUM", "ALMOÇO", "LANCHE DA SAÍDA 1 E 2", "JANTAR", "LANCHE SAÍDA SEGUNDA TURNO"]
        pivot = pivot.reindex([r for r in ordem if r in pivot.index])

        return pivot, alertas, estatisticas, None

    except Exception as e:
        return None, None, None, str(e)


def gerar_consolidado_excel(piv_pos, piv_bor, al_pos, al_bor, st_pos, st_bor):
    """Gera arquivo Excel consolidado."""
    try:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")

        wb = Workbook()
        wb.remove(wb.active)

        h_fill  = PatternFill(start_color="92D050", end_color="92D050", fill_type="solid")
        e_fill  = PatternFill(start_color="D0CECE", end_color="D0CECE", fill_type="solid")
        al_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
        tq_fill = PatternFill(start_color="D0CECE", end_color="D0CECE", fill_type="solid")
        pq_fill = PatternFill(start_color="92D050", end_color="92D050", fill_type="solid")
        lq_fill = PatternFill(start_color="DCE6F1", end_color="DCE6F1", fill_type="solid")

        thin = Border(left=Side(style='thin'), right=Side(style='thin'),
                      top=Side(style='thin'),  bottom=Side(style='thin'))
        ca = Alignment(horizontal='center', vertical='center', wrap_text=False)
        la = Alignment(horizontal='left')

        def escrever_tabela(ws, pivot, empresa, li=1):
            col_count = len(pivot.columns)
            end_col = chr(65 + col_count) if col_count <= 26 else 'A' + chr(64 + col_count - 26)
            ws.merge_cells(f'A{li}:{end_col}{li}')
            c = ws[f'A{li}']; c.value = empresa; c.fill = e_fill
            c.alignment = ca; c.font = Font(bold=True, size=14)
            ws[f'A{li+1}'].value = 'TIPO DE REFEICAO'
            ws[f'A{li+1}'].fill = h_fill; ws[f'A{li+1}'].alignment = ca
            ws[f'A{li+1}'].border = thin; ws[f'A{li+1}'].font = Font(bold=True, size=12)
            for i, col in enumerate(pivot.columns):
                col_letter = chr(66 + i) if i < 24 else 'A' + chr(64 + i - 24)
                cell = ws[f'{col_letter}{li+1}']
                cell.value = str(col); cell.fill = h_fill
                cell.alignment = ca; cell.border = thin; cell.font = Font(bold=True, size=12)
            for r, (idx, row) in enumerate(pivot.iterrows()):
                row_letter = chr(65 + r + 2) if r < 24 else 'A' + chr(64 + r - 22)
                ci = ws[f'A{li+2+r}']; ci.value = idx; ci.border = thin; ci.alignment = la
                for i, val in enumerate(row):
                    cell_col = chr(66 + i) if i < 24 else 'A' + chr(64 + i - 24)
                    cell = ws[f'{cell_col}{li+2+r}']
                    try:
                        cell.value = int(val); cell.number_format = '0'
                    except:
                        cell.value = val
                    cell.border = thin; cell.alignment = ca
            return li + len(pivot) + 4

        # QUANTITATIVO
        ws_q = wb.create_sheet('QUANTITATIVO', 0)
        mapa = {"DESJEJUM": "Desjejum", "ALMOÇO": "Almoço",
                "LANCHE DA SAÍDA 1 E 2": "Lanche", "JANTAR": "Jantar",
                "LANCHE SAÍDA SEGUNDA TURNO": "Lanche Noturno"}
        datas = [c for c in list(piv_pos.columns) + list(piv_bor.columns) if c != 'MÉDIA SEMANAL']
        periodo = f"{min(datas)} a {max(datas)}" if datas else "N/A"

        def escrever_bloco_q(ws, pivot, empresa, li):
            ws.merge_cells(f'A{li}:B{li}')
            c = ws[f'A{li}']; c.value = empresa; c.fill = tq_fill
            c.alignment = ca; c.font = Font(bold=True, size=12); c.border = thin
            ws.merge_cells(f'A{li+1}:B{li+1}')
            c = ws[f'A{li+1}']; c.value = periodo; c.fill = pq_fill
            c.alignment = ca; c.font = Font(bold=True, size=11); c.border = thin
            for col_l, texto in [('A', empresa), ('B', 'Envio')]:
                c = ws[f'{col_l}{li+2}']; c.value = texto; c.fill = pq_fill
                c.alignment = ca; c.font = Font(bold=True, size=11); c.border = thin
            for i, (chave, label) in enumerate(mapa.items()):
                linha = li + 3 + i
                media = int(pivot.loc[chave, 'MÉDIA SEMANAL']) if chave in pivot.index else 0
                c = ws[f'A{linha}']; c.value = label; c.fill = lq_fill
                c.alignment = la; c.font = Font(size=11); c.border = thin
                c = ws[f'B{linha}']; c.value = media; c.number_format = '0'
                c.alignment = ca; c.font = Font(size=11); c.border = thin
            return li + 3 + len(mapa) + 2

        ws_q['A1'].value = 'Bom dia!'
        ws_q['A3'].value = 'Segue HC Atualizado das Empresas Positivo e Boreo.'
        prox = escrever_bloco_q(ws_q, piv_pos, 'Positivo', 5)
        escrever_bloco_q(ws_q, piv_bor, 'Boreo', prox)
        ws_q.column_dimensions['A'].width = 25
        ws_q.column_dimensions['B'].width = 12

        # ALERTAS
        ws_al = wb.create_sheet('ALERTAS', 1)
        al_all = pd.concat([al_pos, al_bor], ignore_index=True) if len(al_pos) > 0 or len(al_bor) > 0 else pd.DataFrame()
        if len(al_all) > 0:
            headers = ['Empresa', 'Tipo', 'Data', 'Hora', 'Nome', 'Detalhes']
            for ci, h in enumerate(headers):
                cell = ws_al.cell(row=1, column=ci+1)
                cell.value = h; cell.fill = al_fill
                cell.font = Font(bold=True, size=11); cell.alignment = ca; cell.border = thin
            for ri, rd in enumerate(al_all.values, start=2):
                for ci, v in enumerate(rd, start=1):
                    cell = ws_al.cell(row=ri, column=ci)
                    cell.value = str(v); cell.border = thin
                    cell.alignment = la if ci in [1, 5, 6] else ca
            ws_al.insert_rows(1, 2)
            ws_al['A1'] = f"TOTAL DE ALERTAS: {len(al_all)}"
            ws_al['A1'].font = Font(bold=True, size=13, color="C00000")
            ws_al['A2'] = f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        else:
            ws_al['A1'] = "Nenhum alerta encontrado!"
            ws_al['A1'].font = Font(bold=True, size=14, color="00B050")

        # FREQUÊNCIA INDIVIDUAL
        ws_fr = wb.create_sheet('FREQUÊNCIA INDIVIDUAL', 2)
        if len(st_pos) > 0 or len(st_bor) > 0:
            st_all = pd.concat([st_pos, st_bor], ignore_index=False).reset_index() if len(st_pos) > 0 else st_bor.reset_index()
            if len(st_all) > 0:
                for ci, h in enumerate(st_all.columns):
                    cell = ws_fr.cell(row=1, column=ci+1)
                    cell.value = h; cell.fill = h_fill
                    cell.font = Font(bold=True, size=11); cell.alignment = ca; cell.border = thin
                for ri, rd in enumerate(st_all.values, start=2):
                    for ci, v in enumerate(rd, start=1):
                        cell = ws_fr.cell(row=ri, column=ci)
                        try:
                            cell.value = int(v); cell.number_format = '0'
                        except:
                            cell.value = str(v)
                        cell.border = thin
                        cell.alignment = la if ci == 2 else ca

        # CONSOLIDADO
        ws_c = wb.create_sheet('CONSOLIDADO', 3)
        prox = escrever_tabela(ws_c, piv_pos, 'POSITIVO', 1)
        escrever_tabela(ws_c, piv_bor, 'BOREO', prox)
        ws_c.column_dimensions['A'].width = 30

        # POSITIVO
        ws_p = wb.create_sheet('POSITIVO', 4)
        escrever_tabela(ws_p, piv_pos, 'POSITIVO', 1)
        ws_p.column_dimensions['A'].width = 30

        # BOREO
        ws_b = wb.create_sheet('BOREO', 5)
        escrever_tabela(ws_b, piv_bor, 'BOREO', 1)
        ws_b.column_dimensions['A'].width = 30

        # Salvar em memória
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)

        return output, f"CONSOLIDADO_REFEICOES_{ts}.xlsx", len(al_all) if len(al_all) > 0 else 0

    except Exception as e:
        return None, None, 0, str(e)


# ============================================================
# ROTAS FLASK
# ============================================================

@app.route('/')
def index():
    """Página principal."""
    return render_template('index.html')


@app.route('/api/processar', methods=['POST'])
def processar():
    """Endpoint para processar arquivos."""
    try:
        # Verificar arquivos
        if 'boreo' not in request.files or 'positivo' not in request.files:
            return jsonify({'erro': 'Envie ambos os arquivos (boreo e positivo)'}), 400

        boreo_file = request.files['boreo']
        positivo_file = request.files['positivo']

        if boreo_file.filename == '' or positivo_file.filename == '':
            return jsonify({'erro': 'Selecione ambos os arquivos'}), 400

        # Processar arquivos
        boreo_bytes = boreo_file.read()
        positivo_bytes = positivo_file.read()

        piv_bor, al_bor, st_bor, err_bor = processar_xlsx(boreo_bytes, 'Boreo')
        if err_bor:
            return jsonify({'erro': f'Erro ao processar Boreo: {err_bor}'}), 400

        piv_pos, al_pos, st_pos, err_pos = processar_xlsx(positivo_bytes, 'Positivo')
        if err_pos:
            return jsonify({'erro': f'Erro ao processar Positivo: {err_pos}'}), 400

        # Gerar arquivo consolidado
        arquivo, nome_arquivo, total_alertas, err_gerar = gerar_consolidado_excel(
            piv_pos, piv_bor,
            al_pos if al_pos is not None else pd.DataFrame(),
            al_bor if al_bor is not None else pd.DataFrame(),
            st_pos if st_pos is not None else pd.DataFrame(),
            st_bor if st_bor is not None else pd.DataFrame()
        )

        if err_gerar:
            return jsonify({'erro': f'Erro ao gerar relatório: {err_gerar}'}), 500

        # Retornar arquivo para download
        arquivo.seek(0)
        return send_file(
            arquivo,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=nome_arquivo
        )

    except Exception as e:
        return jsonify({'erro': f'Erro interno: {str(e)}'}), 500


@app.route('/api/status')
def status():
    """Endpoint de status da API."""
    return jsonify({
        'status': 'online',
        'versao': '2.0',
        'timestamp': datetime.now().isoformat()
    })


# ============================================================
# INICIALIZAÇÃO
# ============================================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)