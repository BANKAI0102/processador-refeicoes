/**
 * Processador de Refeições - Web Version
 * JavaScript para manipulação da interface
 */

document.addEventListener('DOMContentLoaded', function() {
    // ============================================
    // ELEMENTOS DO DOM
    // ============================================
    const fileBoreo = document.getElementById('file-boreo');
    const filePositivo = document.getElementById('file-positivo');
    const hintBoreo = document.getElementById('hint-boreo');
    const hintPositivo = document.getElementById('hint-positivo');
    const chipBoreo = document.getElementById('chip-boreo');
    const chipPositivo = document.getElementById('chip-positivo');
    const barBoreo = document.getElementById('bar-boreo');
    const barPositivo = document.getElementById('bar-positivo');
    const btnProcessar = document.getElementById('btn-processar');
    const actionHint = document.getElementById('action-hint');
    const progressSection = document.getElementById('progress-section');
    const progressFill = document.getElementById('progress-fill');
    const progressPct = document.getElementById('progress-pct');
    const consoleOutput = document.getElementById('console-output');
    const statusText = document.getElementById('status-text');

    // Estado dos arquivos
    let boreoFile = null;
    let positivoFile = null;

    // ============================================
    // UTILITÁRIOS
    // ============================================

    function getTimestamp() {
        const now = new Date();
        return now.toTimeString().split(' ')[0];
    }

    function log(message, type = 'dim') {
        const entry = document.createElement('p');
        entry.className = `log-entry log-${type}`;
        entry.textContent = `[${getTimestamp()}] ${message}`;
        consoleOutput.appendChild(entry);
        consoleOutput.scrollTop = consoleOutput.scrollHeight;
    }

    function setProgress(pct) {
        progressFill.style.width = `${pct}%`;
        progressPct.textContent = pct > 0 ? `${Math.round(pct)}%` : '';
    }

    function setStatus(text, type = '') {
        statusText.textContent = `● ${text}`;
        statusText.className = `status-text ${type}`;
    }

    function updateFileCard(key, filename) {
        const hint = document.getElementById(`hint-${key}`);
        const chip = document.getElementById(`chip-${key}`);
        const bar = document.getElementById(`bar-${key}`);

        hint.textContent = filename;
        hint.style.color = 'var(--fg-secondary)';
        chip.textContent = '✓ Pronto';
        chip.className = 'status-chip ready';
        bar.classList.add('active');

        log(`Arquivo selecionado · ${key.charAt(0).toUpperCase() + key.slice(1)}: ${filename}`, 'info');

        checkReady();
    }

    function checkReady() {
        const ready = boreoFile !== null && positivoFile !== null;
        btnProcessar.disabled = !ready;

        if (ready) {
            actionHint.textContent = 'Clique em Processar para gerar o relatório consolidado';
            actionHint.classList.add('ready');
        } else {
            actionHint.textContent = 'Selecione os dois arquivos para habilitar o processamento';
            actionHint.classList.remove('ready');
        }
    }

    function clearConsole() {
        consoleOutput.innerHTML = '';
    }

    // ============================================
    // HANDLERS DE ARQUIVO
    // ============================================

    fileBoreo.addEventListener('change', function(e) {
        if (this.files.length > 0) {
            boreoFile = this.files[0];
            updateFileCard('boreo', boreoFile.name);
        }
    });

    filePositivo.addEventListener('change', function(e) {
        if (this.files.length > 0) {
            positivoFile = this.files[0];
            updateFileCard('positivo', positivoFile.name);
        }
    });

    // ============================================
    // PROCESSAMENTO
    // ============================================

    btnProcessar.addEventListener('click', async function() {
        if (!boreoFile || !positivoFile) {
            alert('Selecione ambos os arquivos.');
            return;
        }

        // Desabilitar botão e mostrar progresso
        btnProcessar.disabled = true;
        progressSection.style.display = 'block';
        clearConsole();
        setProgress(0);
        setStatus('Executando...', 'processing');

        log('─'.repeat(50), 'dim');
        log('INICIANDO PROCESSAMENTO', 'head');
        log('─'.repeat(50), 'dim');

        try {
            setProgress(5);
            log('Enviando arquivos para processamento...', 'info');

            const formData = new FormData();
            formData.append('boreo', boreoFile);
            formData.append('positivo', positivoFile);

            setProgress(20);
            log('Processando arquivo Boreo...', 'info');

            const response = await fetch('/api/processar', {
                method: 'POST',
                body: formData
            });

            setProgress(80);

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.erro || 'Erro desconhecido');
            }

            setProgress(95);
            log('Arquivo gerado com sucesso!', 'ok');
            log('Preparando download...', 'info');

            // Obter nome do arquivo do header Content-Disposition
            const contentDisposition = response.headers.get('Content-Disposition');
            let filename = `CONSOLIDADO_REFEICOES_${new Date().toISOString().slice(0,10).replace(/-/g,'')}.xlsx`;
            if (contentDisposition) {
                const match = contentDisposition.match(/filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/);
                if (match) {
                    filename = match[1].replace(/['"]/g, '');
                }
            }

            // Fazer download do arquivo
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);

            setProgress(100);
            setStatus('Concluído', 'done');

            log('─'.repeat(50), 'dim');
            log('PROCESSAMENTO CONCLUÍDO COM SUCESSO', 'ok');
            log('─'.repeat(50), 'dim');
            log(`Arquivo salvo: ${filename}`, 'info');

            // Mostrar mensagem de sucesso
            showSuccessMessage(filename);

        } catch (error) {
            log('─'.repeat(50), 'dim');
            log(`ERRO: ${error.message}`, 'err');
            log('─'.repeat(50), 'dim');
            setStatus('Erro', 'error');
            alert(`Erro ao processar: ${error.message}`);
            btnProcessar.disabled = false;
        }
    });

    function showSuccessMessage(filename) {
        // Criar mensagem de sucesso
        const successDiv = document.createElement('div');
        successDiv.className = 'download-success';
        successDiv.innerHTML = `
            <h3>✅ Download Concluído!</h3>
            <p>Arquivo: ${filename}</p>
        `;

        // Inserir após o console
        const consoleSection = document.querySelector('.console-section');
        consoleSection.parentNode.insertBefore(successDiv, consoleSection.nextSibling);

        // Remover após 5 segundos
        setTimeout(() => {
            successDiv.remove();
        }, 10000);
    }

    // ============================================
    // DRAG AND DROP (opcional)
    // ============================================

    const cards = document.querySelectorAll('.file-card');

    cards.forEach(card => {
        const input = card.querySelector('input[type="file"]');
        const key = input.id.replace('file-', '');

        card.addEventListener('dragover', function(e) {
            e.preventDefault();
            card.style.borderColor = 'var(--fg-green)';
        });

        card.addEventListener('dragleave', function(e) {
            e.preventDefault();
            card.style.borderColor = '';
        });

        card.addEventListener('drop', function(e) {
            e.preventDefault();
            card.style.borderColor = '';

            if (e.dataTransfer.files.length > 0) {
                const file = e.dataTransfer.files[0];
                if (file.name.endsWith('.xlsx')) {
                    input.files = e.dataTransfer.files;
                    if (key === 'boreo') {
                        boreoFile = file;
                        updateFileCard('boreo', file.name);
                    } else {
                        positivoFile = file;
                        updateFileCard('positivo', file.name);
                    }
                } else {
                    log('Apenas arquivos .xlsx são aceitos', 'warn');
                }
            }
        });
    });

});