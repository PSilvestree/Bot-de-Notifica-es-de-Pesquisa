import requests
from bs4 import BeautifulSoup
import smtplib
import os  # Necessário para verificar se o arquivo existe
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --- CONFIGURAÇÕES ---
TERMO_PESQUISA = "historias em quadrinhos afro-brasileira"
EMAIL_REMETENTE = "email"
EMAIL_DESTINARIO = "email"
SENHA_APP = "xxxx xxxx xxxx xxx"
ARQUIVO_HISTORICO = "enviados.txt" # Nome do arquivo que servirá de banco de dados

def carregar_historico():
    """Lê o arquivo e retorna um conjunto (set) com os links já enviados."""
    if not os.path.exists(ARQUIVO_HISTORICO):
        return set()
    with open(ARQUIVO_HISTORICO, "r") as f:
        return set(line.strip() for line in f)

def salvar_no_historico(link):
    """Adiciona um novo link ao arquivo de texto."""
    with open(ARQUIVO_HISTORICO, "a") as f:
        f.write(link + "\n")

def buscar_artigos(termo):
    print(f"Iniciando busca por: {termo}...")
    historico = carregar_historico() # Busca o que já foi enviado
    url = f"https://scholar.google.com.br/scholar?q={termo.replace(' ', '+')}"
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        resultados = []

        # O Google Scholar usa 'div' com classe 'gs_ri' para cada resultado
        for item in soup.find_all('div', class_='gs_ri')[:10]:
            titulo_tag = item.find('h3', class_='gs_rt')
            if titulo_tag and titulo_tag.find('a'):
                link = titulo_tag.find('a')['href']
                titulo = titulo_tag.text.strip()
                
                # VERIFICAÇÃO: Se o link NÃO estiver no histórico, adicionamos à lista
                if link not in historico:
                    resultados.append(f"Título: {titulo}\nLink: {link}\n")
                    salvar_no_historico(link) # Salva para não repetir na próxima vez
                else:
                    print(f"Já enviado anteriormente: {titulo[:40]}...")

        return resultados[:5] # Envia apenas os 5 novos mais recentes
    except Exception as e:
        print(f"Erro na busca: {e}")
        return []

def enviar_email(conteudo):
    if not conteudo:
        print("Nenhuma novidade encontrada para os termos da busca.")
        return

    mensagem = MIMEMultipart()
    mensagem['From'] = EMAIL_REMETENTE
    mensagem['To'] = EMAIL_DESTINARIO
    mensagem['Subject'] = f"Novidades de Pesquisa: {TERMO_PESQUISA}"
    
    corpo = "Olá! Encontrei novos artigos para sua pesquisa:\n\n" + "\n".join(conteudo)
    mensagem.attach(MIMEText(corpo, 'plain'))

    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(EMAIL_REMETENTE, SENHA_APP)
        server.send_message(mensagem)
        server.quit()
        print("E-mail com novidades enviado com sucesso!")
    except Exception as e:
        print(f"Erro no envio: {e}")

if __name__ == "__main__":
    novos_artigos = buscar_artigos(TERMO_PESQUISA)
    enviar_email(novos_artigos)