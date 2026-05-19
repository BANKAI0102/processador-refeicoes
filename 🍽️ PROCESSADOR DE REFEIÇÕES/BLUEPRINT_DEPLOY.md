# 🎉 DEPLOY AUTOMÁTICO - PROCESSADOR DE REFEIÇÕES
## Render Blueprint - Deploy em 1 Clique!

---

## 📋 PRÉ-REQUISITOS

1. ✅ Conta no GitHub: https://github.com
2. ✅ Conta na Render: https://render.com (login com GitHub)

---

## 🚀 DEPLOY AUTOMÁTICO (RENDER BLUEPRINT)

### Passo 1: Criar Repositório no GitHub

1. Acesse: **https://github.com/new**
2. Preencha:
   - **Repository name:** `processador-refeicoes`
   - **Description:** `Consolidador de relatórios de refeições - Positivo e Boreo`
   - **Owner:** `BANKAI0102`
   - **Visibility:** ✅ Public
   - ❌ **NÃO marque** "Add a README file"
3. Clique **"Create repository"**

### Passo 2: Upload dos Arquivos

Após criar o repositório, a página mostra instruções. Use este comando:

```bash
# Clone o repositório vazio
git clone https://github.com/BANKAI0102/processador-refeicoes.git
cd processador-refeicoes

# Crie a estrutura de pastas
mkdir -p app/templates app/static/css app/static/js

# Copie todos os arquivos do projeto (baixe de onde entregamos)
# app.py, requirements.txt, render.yaml, README.md, .gitignore
# app/templates/index.html
# app/static/css/style.css
# app/static/js/app.js

# Commit e push
git add .
git commit -m "Processador de Refeições v2.0 - Web Version"
git push -u origin main
```

### Passo 3: Deploy na Render (1 Clique!)

1. Acesse: **https://render.com/blueprints**
2. Clique **"Connect to a Blueprint"**
3. Selecione **"New Blueprint Instance"**
4. Conecte sua conta **GitHub** (autorize se necessário)
5. Na tela de configuração:
   - **GitHub Repo:** `BANKAI0102/processador-refeicoes`
   - **Repo Access:** ✓ (pode deixar "Only repositories I have access to")
6. O `render.yaml` será detectado automaticamente
7. Clique **"Apply"** ou **"Create Blueprint"**
8. Aguarde ~2-3 minutos para o deploy!

### Passo 4: Acesse seu App!

Após o deploy, a Render mostrará a URL do seu app:
- Exemplo: `https://processador-refeicoes.onrender.com`

---

## 🔧 ARQUIVOS NECESSÁRIOS

Copie estes arquivos para a pasta do projeto:

### Na raiz (`processador-refeicoes/`):
```
app.py
requirements.txt
render.yaml
README.md
.gitignore
```

### Na pasta `app/`:
```
app/templates/index.html
app/static/css/style.css
app/static/js/app.js
```

---

## 📝 CONTEÚDO DOS ARQUIVOS

### `app.py` - Backend Flask
```python
# (Código completo fornecido anteriormente)
```

### `requirements.txt` - Dependências
```
flask==3.0.0
gunicorn==21.2.0
pandas==2.1.4
openpyxl==3.1.2
numpy==1.26.2
```

### `render.yaml` - Config Render
```yaml
services:
  - type: web
    name: processador-refeicoes
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app --bind 0.0.0.0:$PORT
    plan: free
    pythonVersion: "3.11"
    healthCheckPath: /api/status
```

---

## 🎯 RESULTADO FINAL

| Item | Status | Link |
|------|--------|------|
| Repositório GitHub | ✅ | https://github.com/BANKAI0102/processador-refeicoes |
| App na Render | ✅ | https://processador-refeicoes.onrender.com |
| Código Fonte | ✅ | Público e disponível |

---

## ⚠️ PROBLEMAS COMUNS

### "Repository not found"
→ Verifique se criou o repositório no GitHub
→ Verifique se o nome está correto: `processador-refeicoes`

### "Build failed"
→ Verifique se `requirements.txt` está na raiz
→ Verifique se `app.py` está na raiz

### "Authentication failed" (Git)
→ Você precisa de um **Personal Access Token** do GitHub
→ Settings → Developer settings → Personal access tokens
→ Gere um token com escopo `repo`

---

## ⏱️ TEMPO ESTIMADO

- Criar repositório: 1 minuto
- Upload dos arquivos: 2 minutos
- Deploy Render: 3 minutos
- **Total: ~6 minutos**

---

## 📞 SUPORTE

Se tiver dúvidas durante o processo, me avise! Posso ajudar com:
- Correção de erros
- Explicação de qualquer passo
- Configuração adicional

**Bom deploy! 🚀**