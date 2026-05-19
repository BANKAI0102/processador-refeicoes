#!/bin/bash
# Script para fazer deploy no GitHub

echo "📦 Processador de Refeições - Deploy GitHub"
echo "============================================"

# Perguntar nome do repositório
read -p "Nome do repositório (padrão: processador-refeicoes): " repo_name
repo_name=${repo_name:-processador-refeicoes}

# GitHub username
read -p "Seu usuário GitHub: " github_user

if [ -z "$github_user" ]; then
    echo "❌ Erro: Informe seu usuário do GitHub"
    exit 1
fi

echo ""
echo "📝 Passos para configurar o GitHub:"
echo "====================================="
echo ""
echo "1. Acesse: https://github.com/new"
echo "2. Repository name: $repo_name"
echo "3. Deixe 'Public' selecionado (ou 'Private' se preferir)"
echo "4. NÃO Marque 'Initialize this repository with a README'"
echo "5. Clique em 'Create repository'"
echo ""
read -p "Pressione Enter quando criar o repositório no GitHub..."

# Configurar remote
echo ""
echo "🔗 Configurando remote..."
cd /workspace
git remote add origin https://github.com/$github_user/$repo_name.git
git branch -M main
git push -u origin main

echo ""
echo "✅ Deploy para GitHub concluído!"
echo ""
echo "📌 Próximos passos:"
echo "   1. Acesse: https://github.com/$github_user/$repo_name"
echo "   2. Faça deploy na Render automaticamente ou manualmente"
echo ""
echo "🚀 Deploy no Render:"
echo "   Acesse: https://render.com/blueprints"
echo "   - Conecte seu repositório GitHub"
echo "   - O render.yaml será detectado automaticamente"
echo "   - Clique em 'Apply'"