# db/db_operations.py
from google.cloud import bigquery
from collections import defaultdict
import os

# Define o caminho do arquivo de credenciais do Google Cloud
# O 'r' antes da string garante que a barra invertida seja interpretada corretamente
json_file_path = r"C:\Users\edrocha\Documents\Arquivos_json\GoogleCredentials_laboratorio-eng-dados.json"

# Defina a variável de ambiente para as credenciais
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = json_file_path

def get_logins_and_codes():
    """
    Busca os dados de login, senha e códigos de extração do BigQuery.
    Agrupa os códigos por login e retorna uma lista de dicionários.
    
    Atenção: A autenticação é feita automaticamente via Application Default Credentials (ADC).
    """
    client = bigquery.Client(project='laboratorio-eng-dados')

    query = """
        SELECT login, senha, codigo 
        FROM `laboratorio-eng-dados.gov_dados.logins_portal`
        WHERE portal = 'Webtran'
    """
    
    query_job = client.query(query)
    results = query_job.result()

    # Dicionário para agrupar os códigos por login e armazenar a senha
    logins_agrupados = defaultdict(lambda: {'senha': '', 'codigos': []})

    for row in results:
        login = row['login']
        senha = row['senha']
        codigo = row['codigo']
        
        # Armazena a senha e adiciona o código à lista correspondente
        logins_agrupados[login]['senha'] = senha
        logins_agrupados[login]['codigos'].append(codigo)

    # Converte o dicionário em uma lista no formato desejado
    lista_final = []
    for login, dados in logins_agrupados.items():
        lista_final.append({
            'login': login,
            'senha': dados['senha'],
            'codigos': dados['codigos']
        })
        
    return lista_final