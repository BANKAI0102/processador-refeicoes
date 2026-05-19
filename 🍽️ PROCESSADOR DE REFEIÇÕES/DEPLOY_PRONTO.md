# ============================================
# ✅ DEPLOY CONFIGURADO - PRONTO PARA USAR
# ============================================

## 📦 ARQUIVOS CRIADOS

O projeto foi preparado e está pronto para deploy:

```
/workspace/
├── processador-refeicoes-v2.tar.gz  ← BAIXE ESTE ARQUIVO
├── GITHUB_RENDER_GUIDE.md            ← GUIDE COMPLETO
└── app/                              ← CÓDIGO FONTE
    ├── app.py              (Flask - Backend)
    ├── requirements.txt    (Dependências)
    ├── render.yaml         (Config Render)
    ├── README.md           (Documentação)
    ├── .gitignore
    └── app/
        ├── templates/index.html
        └── static/
            ├── css/style.css
            └── js/app.js
```

## 🌐 JÁ DEPLOYADO (TESTE)

**URL temporária:** https://dmyufchioz37.space.minimax.io

Você pode testar a aplicação agora!

## ============================================
# 🚀 DEPLOY PERMANENTE (GITHUB + RENDER)
# ============================================

### PASSO 1: Baixe o arquivo compactado

1. Faça download de `processador-refeicoes-v2.tar.gz`
2. Extraia em uma pasta no seu computador
3. Você terá a pasta `app/` com todos os arquivos

### PASSO 2: Crie o repositório no GitHub

1. Acesse: https://github.com/new
2. **Repository name:** `processador-refeicoes`
3. **Description:** `Consolidador de relatórios de refeições - Positivo e Boreo`
4. **Visibility:** Public (para deploy gratuito na Render)
5. **Initialize:** NÃO marque "Add a README file"
6. Clique **"Create repository"**

### PASSO 3: Configure o Git no seu computador

Abra o terminal (PowerShell no Windows ou Terminal no Mac/Linux):

```bash
# Entre na pasta extraída
cd caminho/para/processador-refeicoes/app

# Inicialize o Git
git init

# Adicione o remote (substitua SEU_TOKEN pelo seu Personal Access Token)
git remote add origin https://github.com/BANKAI0102/processador-refeicoes.git

# Adicione arquivos
git add .

# Commit
git commit -m "Processador de Refeições v2.0 - Web Version"

# Push
git branch -M main
git push -u origin main
```

### PASSO 4: Deploy na Render

#### Opção A: Blueprint (Recomendado - Automático)

1. Acesse: https://render.com/blueprints
2. Clique **"Connect to a Blueprint"**
3. Selecione **"New Blueprint Instance"**
4. Conecte sua conta GitHub
5. Selecione o repositório: `BANKAI0102/processador-refeicoes`
6. O `render.yaml` será detectado automaticamente
7. Clique **"Apply"**
8. Aguarde ~2-3 minutos

#### Opção B: Web Service (Manual)

1. Acesse: https://render.com
2. Clique **"New +"** → **"Web Service"**
3. Configure:
   - **Connect**: `BANKAI0102/processador-refeicoes`
   - **Branch**: `main`
   - **Name**: `processador-refeicoes`
   - **Region**: São Paulo
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Plan**: Free
4. Clique **"Create Web Service"**

## ============================================
# 📝 IMPORTANTE
# ============================================

### Criar Personal Access Token no GitHub (necessário para push)

1. Acesse: https://github.com/settings/tokens
2. Clique **"Generate new token"** (classic)
3. Configure:
   - **Name**: deploy-key
   - **Expiration**: 30 days
   - **Scopes**: Marque `repo` (todos)
4. Clique **"Generate token"**
5. **COPIE O TOKEN** - você precisará dele como senha

### Ao fazer push, quando pedir senha:
- **Username:** BANKAI0102
- **Password:** Cole o token (não sua senha do GitHub)

## ============================================
# 🔧 ESTRUTURA DO PROJETO
# ============================================

```
processador-refeicoes/
├── app.py              ← APLICATIVO FLASK (raiz)
├── requirements.txt    ← pip install flask pandas openpyxl numpy gunicorn
├── render.yaml         ← Configuração automática do Render
├── .gitignore          ← Arquivos ignorados pelo Git
├── README.md           ← Documentação
└── app/
    ├── templates/
    │   └── index.html  ← Interface web
    └── static/
        ├── css/
        │   └── style.css
        └── js/
            └── app.js
```

## ============================================
# ✅ RESULTADO
# ============================================

Após completar os passos:
- ✅ Código no GitHub: https://github.com/BANKAI0102/processador-refeicoes
- ✅ App na Render: URL fornecida pela plataforma
- ✅ Qualquer pessoa pode acessar e usar!

## ============================================
# 📞 DÚVIDAS?
# ============================================

Leia o arquivo `GITHUB_RENDER_GUIDE.md` para instruções detalhadas.

Se precisar de ajuda, me avise!