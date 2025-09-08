# settings/setts.py
from datetime import date
import os

# As variáveis de login e senha foram removidas, pois agora virão do BigQuery

DATA_HOJE = str(date.today())

# Caminho absoluto da pasta onde o script está sendo executado
BASE_DIR = os.getcwd()

PASTA_BASE = os.path.join(BASE_DIR, "Arquivos_Webtran")

# Pasta para downloads. O nome do login será adicionado dinamicamente no main.py.
# Foi ajustado para usar a pasta 'Downloads_Webtran' como base, conforme solicitado.
PASTA_DOWNLOADS_WEBTRAN = os.path.join(PASTA_BASE, "Downloads_Webtran")

# Pasta para os arquivos processados e filtrados
PASTA_GERAL_FILTRADA = os.path.join(PASTA_BASE, "Webtran_Bradesco_Geral")

# Pasta para uma versão da rotina com outro formato ou regras
PASTA_ROTINA = os.path.join(PASTA_BASE, "Webtran_Bradesco_Rotina")

PASTA_DESTINO_GERAL = r"C:\Users\edrocha\Arthur J. Gallagher & Co\GGBLATAM Collab Brazil - WEBTRAN\Setembro"
PASTA_DESTINO_ROTINA = r"C:\Users\edrocha\Documents\Webtram_Bradesco_Rotina\Setembro"

# Pasta onde os arquivos de log serão salvos
PASTA_LOGS = os.path.join(BASE_DIR, "Logs_Webtran")