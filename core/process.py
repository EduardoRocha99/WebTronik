# core/process.py
import os
import shutil
import zipfile
from collections import defaultdict
from settings.setts import DATA_HOJE, PASTA_DESTINO_GERAL, PASTA_DESTINO_ROTINA, PASTA_GERAL_FILTRADA, PASTA_ROTINA
from settings.helpers import registrar_log

# ORGANIZAÇÃO GERAL
# Esta função apenas extrai e organiza os arquivos por login.
# A compactação e envio são feitos por uma função separada no final do processo.
def organizar_e_enviar(login, pasta_download):
    # Define o caminho temporário com base no login e na data
    pasta_login = os.path.join(PASTA_GERAL_FILTRADA, f"{login}_{DATA_HOJE}")
    os.makedirs(pasta_login, exist_ok=True)

    # Copia e extrai todos os arquivos .zip da pasta de download
    for arquivo in os.listdir(pasta_download):
        if arquivo.endswith(".zip"):
            zip_path = os.path.join(pasta_download, arquivo)
            destino_zip = os.path.join(pasta_login, arquivo)
            shutil.copy2(zip_path, destino_zip)

            # Extrai o conteúdo do .zip para a pasta de login
            with zipfile.ZipFile(destino_zip, 'r') as zip_ref:
                zip_ref.extractall(pasta_login)

    # Remove os arquivos .zip temporários após a extração
    for nome in os.listdir(pasta_login):
        if nome.endswith(".zip"):
            os.remove(os.path.join(pasta_login, nome))

    registrar_log(f"🗂️ Arquivos do login: {login} organizados para a pasta Geral")


# ORGANIZAÇÃO POR CÓDIGO
# Esta função apenas extrai, limpa e organiza os arquivos por login.
# A compactação e envio são feitos por uma função separada no final do processo.
def organizar_por_codigo_e_enviar(login, pasta_download):
    # Cria a pasta temporária de rotina com base no login
    pasta_rotina_login = os.path.join(PASTA_ROTINA, f"{login}_{DATA_HOJE}")
    os.makedirs(pasta_rotina_login, exist_ok=True)

    # Extrai os .zip diretamente para a pasta temporária de rotina
    for arquivo in os.listdir(pasta_download):
        if arquivo.endswith(".zip"):
            zip_path = os.path.join(pasta_download, arquivo)
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(pasta_rotina_login)
    
    # AQUI ESTÁ A LÓGICA DE LIMPEZA
    # Remove os arquivos que não começam com PC, SN ou PS antes de organizar
    for nome in os.listdir(pasta_rotina_login):
        caminho_completo = os.path.join(pasta_rotina_login, nome)
        if os.path.isfile(caminho_completo) and not nome[:2] in ["PC", "SN", "PS"]:
            os.remove(caminho_completo)

    # Filtra arquivos cujo nome começa com PC, SN ou PS
    arquivos_validos = [f for f in os.listdir(pasta_rotina_login) if f[:2] in ["PC", "SN", "PS"] and f[2:8].isdigit()]

    # Agrupa os arquivos pelo código de 6 dígitos
    grupos = defaultdict(list)
    for nome in arquivos_validos:
        codigo = nome[2:8]
        grupos[codigo].append(nome)

    # Cria subpastas para cada código e move os arquivos correspondentes
    for codigo, arquivos in grupos.items():
        pasta_codigo = os.path.join(pasta_rotina_login, codigo)
        os.makedirs(pasta_codigo, exist_ok=True)
        for nome in arquivos:
            shutil.move(os.path.join(pasta_rotina_login, nome), os.path.join(pasta_codigo, nome))
    
    registrar_log(f"🗂️ Arquivos do login: {login} organizados para a pasta Rotina")


# --- FUNÇÕES PARA AGRUPAR E FINALIZAR O ENVIO ---
# ATENÇÃO: Essas funções devem ser chamadas UMA ÚNICA VEZ, após todos os logins terem sido processados.

def finalizar_envio_geral():
    # Define o caminho da pasta de agrupamento
    pasta_agrupamento = os.path.join(PASTA_GERAL_FILTRADA, f"Webtran_Bradesco_{DATA_HOJE}")
    os.makedirs(pasta_agrupamento, exist_ok=True)

    # Move todas as pastas de login para dentro da pasta de agrupamento
    for pasta in os.listdir(PASTA_GERAL_FILTRADA):
        # AQUI ESTÁ A CORREÇÃO: Verifica se o nome da pasta NÃO é o nome da pasta de agrupamento
        if f"_{DATA_HOJE}" in pasta and pasta != f"Webtran_Bradesco_{DATA_HOJE}":
            shutil.move(os.path.join(PASTA_GERAL_FILTRADA, pasta), pasta_agrupamento)        
    
    # Compacta a pasta de agrupamento
    zip_nome = f"Webtran_Bradesco_{DATA_HOJE}"
    zip_caminho_temporario = shutil.make_archive(
        os.path.join(PASTA_GERAL_FILTRADA, zip_nome),
        'zip',
        root_dir=pasta_agrupamento
    )
    
    destino_final_zip = os.path.join(PASTA_DESTINO_GERAL, f"{zip_nome}.zip")
    shutil.copy2(zip_caminho_temporario, destino_final_zip)
    
    # Remove a pasta temporária de agrupamento
    shutil.rmtree(pasta_agrupamento)
    registrar_log(f"📂 Pasta enviada para o SharePoint Geral.")


def finalizar_envio_rotina():
    # Define o caminho da pasta de agrupamento
    pasta_agrupamento = os.path.join(PASTA_ROTINA, f"Webtran_Bradesco_Rotina_{DATA_HOJE}")
    os.makedirs(pasta_agrupamento, exist_ok=True)

    # Move todas as pastas de login para dentro da pasta de agrupamento
    for pasta in os.listdir(PASTA_ROTINA):
        if f"_{DATA_HOJE}" in pasta and pasta != f"Webtran_Bradesco_Rotina_{DATA_HOJE}":
            shutil.move(os.path.join(PASTA_ROTINA, pasta), pasta_agrupamento)
    
    # Compacta a pasta de agrupamento
    zip_nome = f"Webtran_Bradesco_Rotina_{DATA_HOJE}"
    zip_caminho_temporario = shutil.make_archive(
        os.path.join(PASTA_ROTINA, zip_nome),
        'zip',
        root_dir=pasta_agrupamento
    )
    
    destino_final_zip = os.path.join(PASTA_DESTINO_ROTINA, f"{zip_nome}.zip")
    shutil.copy2(zip_caminho_temporario, destino_final_zip)
    
    # Remove a pasta temporária de agrupamento
    shutil.rmtree(pasta_agrupamento)
    registrar_log(f"📂 Pasta envida para o SharePoint Rotina.")