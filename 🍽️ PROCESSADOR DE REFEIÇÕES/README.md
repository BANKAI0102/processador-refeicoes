# Processador de Refeições - Web Version

Uma versão web do Processador de Refeições que permite consolidar relatórios de refeições das empresas Positivo e Boreo.

## Funcionalidades

- Upload de arquivos Excel (.xlsx) das empresas Positivo e Boreo
- Classificação automática de refeições por horário
- Detecção de alertas (sem nome, horários atípicos, duplicatas, intervalos curtos)
- Geração de relatório consolidado em Excel com múltiplas abas
- Interface responsiva com design moderno

## Tecnologias

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Processamento de dados**: Pandas, OpenPyXL, NumPy

## Instalação Local

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/processador-refeicoes.git
cd processador-refeicoes
```

2. Crie um ambiente virtual e instale as dependências:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

3. Execute a aplicação:
```bash
python app.py
```

4. Acesse no navegador: `http://localhost:5000`

## Deploy na Render

### Deploy Automático (Recomendado)

1. Fork este repositório no GitHub
2. Acesse [render.com](https://render.com) e faça login
3. Clique em "New +" → "Blueprint"
4. Conecte seu repositório GitHub
5. O arquivo `render.yaml` será detectado automaticamente
6. Clique em "Apply" para fazer o deploy

### Deploy Manual

1. Crie um novo Web Service na Render
2. Conecte ao repositório GitHub
3. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
4. Clique em "Create Web Service"

## Estrutura do Projeto

```
processador-refeicoes/
├── app/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── app.js
│   └── templates/
│       └── index.html
├── app.py              # Aplicação principal
├── requirements.txt   # Dependências Python
├── render.yaml        # Configuração do Render
└── README.md          # Este arquivo
```

## Campos esperados nos arquivos Excel

Os arquivos devem conter as seguintes colunas:
- `Data Acesso` - Data do registro
- `Hora Acesso` - Hora do registro
- `Nome` - Nome do colaborador

## Licença

Este projeto está sob a licença MIT.

## Autor

Processador de Refeições v2.0