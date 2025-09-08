# main.py
import time
from datetime import datetime
import os
import shutil

# Importa a variável de nome da pasta de downloads e a data de hoje
from settings.setts import PASTA_DOWNLOADS_WEBTRAN, PASTA_GERAL_FILTRADA, PASTA_ROTINA, DATA_HOJE
from settings.helpers import limpar_pastas, criar_pastas, registrar_log
from core.extract import realizar_extracao
# Importa as novas funções de organização e finalização
from core.process import organizar_e_enviar, organizar_por_codigo_e_enviar, finalizar_envio_geral, finalizar_envio_rotina
from db.db_operations import get_logins_and_codes

def run_rpa():
    """Função principal que orquestra todo o processo do RPA."""
    
    inicio = time.time()
    
    # 1. Busca os dados de login e códigos no BigQuery (Fase 1 - Preparação)
    try:
        dados_extracao = get_logins_and_codes()
        if not dados_extracao:
            registrar_log("⚠️ Nenhum dado de extração encontrado no BigQuery. Encerrando o processo.")
            return
        
        registrar_log("✅ Dados de extração carregados com sucesso do BigQuery.")
    except Exception as e:
        registrar_log(f"❌ Erro ao carregar dados do BigQuery: {e}")
        return

    # Limpa as pastas de trabalho, exceto a pasta de downloads que será tratada individualmente
    limpar_pastas(PASTA_GERAL_FILTRADA, PASTA_ROTINA)
    registrar_log("🧼 Ambiente limpo e pastas de processamento recriadas.")

    # 2. Primeira Fase: Extração e Processamento - Loop para cada login
    for dados in dados_extracao:
        login = dados['login']
        senha = dados['senha']
        codigos = dados['codigos']
        
        # Cria a pasta de download com o nome 'login_data' para cada extração
        pasta_download_login = os.path.join(PASTA_DOWNLOADS_WEBTRAN, f"{login}_{DATA_HOJE}")
        
        try:
            # Limpa e recria a pasta do login para cada extração
            limpar_pastas(pasta_download_login)
            
            # --- INÍCIO DA LÓGICA CORRIGIDA ---
            # Executa o processo de extração para o login e códigos atuais
            realizar_extracao(login, senha, codigos, pasta_download_login)

            # Executa o processo de organização para os arquivos extraídos
            # ATENÇÃO: Essas funções agora APENAS organizam os arquivos, não compactam nem enviam
            organizar_e_enviar(login, pasta_download_login)
            organizar_por_codigo_e_enviar(login, pasta_download_login)
            
            # Limpa a pasta do login após o processamento
            shutil.rmtree(pasta_download_login)
            
            # --- FIM DA LÓGICA CORRIGIDA ---

        except Exception as e:
            # Captura e registra o erro, mas permite que o loop continue
            registrar_log(f"❌ Não foi possível realizar o acesso para o Login: {login}. Erro: {e}")
            
            # Se a extração falhou, remove a pasta para evitar processamento indevido
            if os.path.exists(pasta_download_login):
                shutil.rmtree(pasta_download_login)
            
            continue # Passa para a próxima iteração do loop
    
    # --- TERCEIRA E ÚLTIMA FASE: COMPACTAÇÃO E ENVIO FINAL ---
    # As funções de finalização são chamadas APENAS UMA VEZ, após o loop de extração.
    registrar_log("\n--- 📦 Iniciando a fase de compactação e envio final. ---")
    finalizar_envio_geral()
    finalizar_envio_rotina()
    
    fim = time.time()
    
    # Finaliza a rotina e registra o tempo total
    registrar_log(f"\n--- 📌 Processo finalizado com sucesso em: {datetime.now().strftime('%d/%m/%Y')} ---")
    duracao = fim - inicio
    horas, resto = divmod(duracao, 3600)
    minutos, segundos = divmod(resto, 60)
    registrar_log(f"⏱️ Tempo total de execução: {int(horas):02}h {int(minutos):02}min {int(segundos):02}s")

if __name__ == "__main__":
    run_rpa()