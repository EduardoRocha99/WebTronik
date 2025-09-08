# core/extract.py
from playwright.sync_api import sync_playwright
import os
from core.auth import gerar_url_login
from settings.helpers import registrar_log

# Função principal de extração, agora aceitando login, senha e códigos como argumentos
def realizar_extracao(login, senha, codigos, pasta_download):
    # Registra início da extração no log
    registrar_log(f"--- 🔁 Extração iniciada para o login: {login} ---")

    with sync_playwright() as p:
        # Inicia navegador Chromium em modo invisível (headless=True)
        # O modo headless é mais rápido e ideal para produção
        browser = p.chromium.launch(headless=True)

        # Configura o contexto do navegador para aceitar downloads
        context = browser.new_context(accept_downloads=True)

        # Abre uma nova página (aba)
        page = context.new_page()

        # Acessa a URL de login com autenticação embutida
        page.goto(gerar_url_login(login, senha))

        registrar_log(f"⬇️ Extraindo arquivos... ")

        # Loop para processar os códigos fornecidos na lista
        for codigo in codigos:
            campo = page.locator('input[name="CODTRAN"]')

            # Dá foco no campo
            campo.click()
            page.dispatch_event('input[name="CODTRAN"]', 'focus')

            # Limpa qualquer conteúdo anterior com Ctrl+A e Delete
            page.keyboard.press('Control+A')
            page.keyboard.press('Delete')

            # Digita o novo código
            page.keyboard.type(codigo)

            # Dispara o evento de "blur" (perda de foco), como se saísse do campo
            page.dispatch_event('input[name="CODTRAN"]', 'blur')

            # Aguarda o início do download após o clique no botão de submit
            with page.expect_download() as download_info:
                page.click('input[type="submit"]')  # Clica no botão de envio

            # Quando o download estiver disponível, salva o arquivo na pasta configurada
            download = download_info.value
            download.save_as(os.path.join(pasta_download, download.suggested_filename))

        # Fecha o navegador ao final da rotina
        browser.close()

    # Log de conclusão
    registrar_log(f"✅ Extração concluída para o login: {login}")