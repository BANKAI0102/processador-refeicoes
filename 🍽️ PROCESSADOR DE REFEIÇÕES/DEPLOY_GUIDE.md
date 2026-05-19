# ============================================
# GUIDE DE DEPLOY - PROCESSADOR DE REFEIÇÕES
# ============================================

## 1. Deploy no GitHub

### Opção A: Via Terminal (Recomendado)

1. Acesse https://github.com e faça login
2. Clique em "New repository"
3. Nome: `processador-refeicoes` (ou outro de sua preferência)
4. Selecione "Public" (para deploy gratuito na Render)
5. NÃO marque "Initialize with README"
6. Clique "Create repository"

7. No terminal, execute:
```bash
cd /workspace

# Adicione o remote (substitua SEU_USUARIO pelo seu usuário GitHub)
git remote add origin https://github.com/SEU_USUARIO/processador-refeicoes.git

# Renomeie a branch para main
git branch -M main

# Faça o push
git push -u origin main
```

### Opção B: Via GitHub Desktop

1. Clone o repositório criado no GitHub
2. Copie os arquivos da pasta `/workspace/app/` para o repositório local
3. Commit e Push

## 2. Deploy na Render

### Deploy Automático (Blueprints)

1. Acesse https://render.com/blueprints
2. Clique em "New Blueprint Instance"
3. Conecte sua conta GitHub
4. Selecione o repositório `processador-refeicoes`
5. O arquivo `render.yaml` será detectado automaticamente
6. Clique "Apply"

### Deploy Manual

1. Acesse https://render.com
2. Clique em "New +" → "Web Service"
3. Conecte ao repositório GitHub
4. Configure:
   - **Name**: `processador-refeicoes`
   - **Region**: Choose nearest
   - **Branch**: `main`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Plan**: Free

5. Clique "Create Web Service"

## 3. Após o Deploy

1. Acesse a URL do seu serviço na Render
2. Teste o upload dos arquivos Excel
3. Verifique se o download do relatório funciona

## 4. Customização (Opcional)

Para usar seu próprio domínio:
1. Na Render, vá em Settings → Custom Domains
2. Adicione seu domínio
3. Configure DNS conforme instruções

## 5. Troubleshooting

### Erro de Build
- Verifique se `requirements.txt` está correto
- Verifique se `app.py` está na raiz

### Erro 500
- Verifique logs no dashboard da Render
- O arquivo pode estar corrompido

### Arquivo não baixa
- Limpe cache do navegador
- Tente em outro navegador

---

## Estrutura de Arquivos para Commit

```
processador-refeicoes/
├── app.py              ✅ (raiz)
├── requirements.txt    ✅ (raiz)
├── render.yaml         ✅ (raiz)
├── README.md          ✅ (raiz)
├── .gitignore         ✅ (raiz)
└── app/               ✅
    ├── templates/
    │   └── index.html
    └── static/
        ├── css/
        │   └── style.css
        └── js/
            └── app.js
```

---

**Pronto!** Após seguir estes passos, qualquer pessoa poderá acessar
seu Processador de Refeições através da URL da Render.