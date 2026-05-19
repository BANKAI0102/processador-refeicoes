# ============================================
# GUIA DE DEPLOY - PROCESSADOR DE REFEIÇÕES
# ============================================
# Execute os comandos abaixo NO SEU TERMINAL
# ============================================

## PASSO 1: Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Repository name: `processador-refeicoes`
3. Description: `Consolidador de relatórios de refeições - Positivo e Boreo`
4. Selecione: Public (para deploy gratuito)
5. NÃO marque "Initialize this repository with a README"
6. Clique "Create repository"

## PASSO 2: Clonar e Configurar (No Terminal)

Abra o terminal e execute:

```bash
# Navegue até onde quer guardar o projeto
cd ~/Documents

# Clone o repositório (vazio ainda)
git clone https://github.com/BANKAI0102/processador-refeicoes.git

# Entre na pasta
cd processador-refeicoes

# Copie todos os arquivos do diretório app/ que criamos
# Para isso, baixe ou copie manualmente os arquivos

# OU use o arquivo compactado que vou gerar
```

## PASSO 3: Alternative - Download dos Arquivos

Baixe os arquivos do projeto (que já criei) e extraia na pasta do repositório:

### Arquivos necessários:

```
processador-refeicoes/
├── app.py              ← raiz do projeto
├── requirements.txt
├── render.yaml
├── README.md
├── .gitignore
└── app/
    ├── templates/
    │   └── index.html
    └── static/
        ├── css/
        │   └── style.css
        └── js/
            └── app.js
```

## PASSO 4: Commit e Push

```bash
# Entre na pasta do projeto
cd ~/Documents/processador-refeicoes

# Adicione todos os arquivos
git add .

# Faça o commit
git commit -m "Initial commit: Processador de Refeições v2.0 - Web Version"

# Push para o GitHub
git push -u origin main
```

## ============================================
# DEPLOY NA RENDER (Após GitHub)
# ============================================

### Opção A: Deploy Automático (Blueprint)

1. Acesse: https://render.com/blueprints
2. Clique em "New Blueprint Instance"
3. Conecte sua conta GitHub (authorize)
4. Selecione o repositório: `processador-refeicoes`
5. O arquivo `render.yaml` será detectado automaticamente
6. Clique "Apply"
7. Aguarde o deploy (~2-3 minutos)

### Opção B: Deploy Manual

1. Acesse: https://render.com
2. Faça login com GitHub
3. Clique "New +" → "Web Service"
4. Configure:
   - **Connect**: `BANKAI0102/processador-refeicoes`
   - **Branch**: `main`
   - **Name**: `processador-refeicoes`
   - **Region**: São Paulo
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Plan**: Free
5. Clique "Create Web Service"

## ============================================
# APÓS DEPLOY
# ============================================

1. Acesse a URL fornecida pela Render
2. Teste o upload dos arquivos Excel
3. Verifique o download do relatório

## ============================================
# RESOLUÇÃO DE PROBLEMAS
# ============================================

### Erro: "Authentication failed"
→ Você precisa criar um Personal Access Token no GitHub:
   1. GitHub → Settings → Developer settings
   2. Personal access tokens → Generate new token
   3. Marque: "repo" (controle total)
   4. Copie o token e use como senha

### Erro: "Repository not found"
→ Verifique se criou o repositório no GitHub
→ Verifique se o nome do repositório está correto

### Erro de Build na Render
→ Verifique se `requirements.txt` tem todas as dependências
→ Verifique se `app.py` está na raiz do projeto

## ============================================
# LINKS ÚTEIS
# ============================================

- GitHub: https://github.com/BANKAI0102/processador-refeicoes
- Render: https://render.com
- Documentation: https://render.com/docs

---

**Tempo estimado:** 15-20 minutos para completar

**Dúvidas?** Entre em contato ou peça ajuda!