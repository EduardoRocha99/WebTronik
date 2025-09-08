# 🤖 WEBTRONIK

Projeto desenvolvido em **Python** com a biblioteca **Playwright**, este **Web Scraping** automatiza a extração de arquivos do portal **Webtran Bradesco**. 

O código foi arquitetado para ser modular e de fácil manutenção, garantindo um fluxo de trabalho eficiente de login, extração e envio de arquivos. A solução se integra ao **Google Cloud Platform (GCP)**, utilizando o **BigQuery** como uma ferramenta central para a gestão de credenciais e a orquestração do processo de extração dos arquivos.

---

## 📌 Tecnologias Utilizadas 

- [Python 3.12+](https://www.python.org/)
- [Playwright](https://playwright.dev/python/)
- [Google Cloud BigQuery](https://cloud.google.com/bigquery)

---

## 🚀 Funcionalidades

- **Gerenciamento de Credenciais**: Busca automaticamente logins e códigos de extração no BigQuery.  
- **Login Automático**: Acesso ao sistema via autenticação básica HTTP embutida na URL.  
- **Extração de Arquivos**: Automação com Playwright para download de arquivos `.zip`.  
- **Processamento Dinâmico**: Organização diferenciada para as pastas **Geral** e **Rotina**.  
- **Envio de Arquivos**: Compactação e movimentação para diretórios finais no **SharePoint**.  
- **Registro de Logs**: Criação de logs com carimbo de tempo para auditoria e rastreamento.  

---

## 📂 Estrutura do Projeto

```bash
WEBTRONIK/
│
├── Arquivos_Webtran/              # Arquivos extraídos e organizados (gerado automaticamente)
│
├── Logs_Webtran/                  # Arquivos de log de execução
│
├── core/                          # Lógica principal da automação
│   ├── auth.py
│   ├── extract.py
│   └── process.py
│
├── db/                            # Integração com banco de dados
│   └── db_operations.py
│
├── settings/                      # Configurações 
│   ├── helpers.py
│   └── setts.py
│
├── main.py                        # Script principal que orquestra a execução do projeto
│
├── requirements.txt               # Dependências do projeto
└── .gitignore                     # Arquivos/pastas ignorados pelo Git
```

---

## 🧩 Módulos Explicados

### 🔹 Core
Contém a lógica central da automação: extração, processamento e organização dos arquivos.  

- **auth.py** → Gera a URL de acesso ao Webtran com autenticação básica HTTP.  
- **extract.py** → Usa Playwright para acessar o portal, preencher códigos de extração e baixar arquivos `.zip`.  
- **process.py** → Manipula os arquivos extraídos.  
  - Organização da pasta **Geral** (extração e movimentação).  
  - Organização da pasta **Rotina** (filtro por prefixos `PC`, `SN`, `PS` e criação de subpastas com número das apólices).  
  - Compactação e envio para o SharePoint.  

### 🔹 DB
Integração com o BigQuery.  

- **db_operations.py** → Conecta ao BigQuery e busca logins, senhas e códigos de extração, agrupando os códigos por usuário.  

### 🔹 Settings
Configurações do projeto.  

- **helpers.py** → Funções auxiliares (criação/limpeza de pastas, registro de logs).  
- **setts.py** → Variáveis de configuração (caminhos e diretórios de destino).  

---

## 📋 Estrutura do Log

- ✅ Dados de extração carregados com sucesso do BigQuery.
- 🧼 Ambiente limpo e pastas de processamento recriadas.
- --- 🔁 Extração iniciada para o login: TW07424 --- 
- ️⬇️ Extraindo arquivos...  
- ✅ Extração concluída para o login: TW07424
- 🗂️ Arquivos do login: TW07424 organizados para a pasta Geral
- 🗂️ Arquivos do login: TW07424 organizados para a pasta Rotina
- --- 📦 Iniciando a fase de compactação e envio final. ---
- 📂 Pasta enviada para o SharePoint Geral.
- 📂 Pasta enviada para o SharePoint Rotina.
- --- 📌 Processo finalizado com sucesso em: 05/09/2025 ---
- ️⏱️ Tempo total de execução: 00h 05min 24s

---

## ▶️ Como Executar

### 1️⃣ Clone o repositório
```bash
git clone https://github.com/EduardoRocha99/WebTronik.git
cd WebTronik
```

### 2️⃣ Crie e ative o ambiente virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Instale as dependências
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure as credenciais
As credenciais do **Google Cloud** devem estar salvas localmente e o caminho configurado na variável de ambiente apropriada.  

### 5️⃣ Execute o projeto
```bash
python main.py
```

---

## 📋 Status do Projeto

- ✅ Extração robusta via Playwright
- ✅ Estrutura modular implementada para facilidade na manutenção
- ✅ Integração com **GCP BigQuery**  
- ✅ Organização e agrupamento de arquivos  
- ✅ Envio final para o SharePoint  
- ✅ Projeto Webtran finalizado

---

## 👨‍💻 Autor

Desenvolvido por **Eduardo Rocha**  


