
# Research Alert Bot 🤖📚

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## 📖 Descrição
O **Research Alert Bot** é uma ferramenta desenvolvida em Python para automatizar o monitoramento de novos artigos e publicações no **Google Scholar**. O projeto foi concebido para auxiliar pesquisadores no acompanhamento de termos específicos (como *"histórias em quadrinhos afro-brasileira"*), garantindo que nenhuma publicação relevante seja perdida.

O script realiza o web scraping dos resultados, filtra apenas as novidades que ainda não foram enviadas (utilizando um sistema de logs local) e envia um alerta formatado via e-mail.

## 🎯 Tópicos
`python`, `automation`, `academic-research`, `history`, `web-scraping`, `social-sciences`

## 🚀 Funcionalidades
* **Raspagem Automática:** Coleta dados em tempo real do Google Scholar.
* **Sistema de Persistência:** Utiliza um arquivo de histórico para evitar o envio de links duplicados.
* **Notificação via SMTP:** Envia e-mails formatados com título e link direto para a publicação.
* **Filtro de Relevância:** Configurado para retornar os resultados mais recentes e significativos.

## 🛠️ Tecnologias Utilizadas
* [Python 3.x](https://www.python.org/)
* [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) (Parsing HTML)
* [Requests](https://requests.readthedocs.io/) (Requisições HTTP)
* [SMTPLib](https://docs.python.org/3/library/smtplib.html) (Protocolo de e-mail)

## 💻 Instalação e Uso

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/research-alert-bot.git](https://github.com/seu-usuario/research-alert-bot.git)
   ```

2. **Instale as dependências:**
   ```bash
   pip install requests beautifulsoup4
   ```

3. **Configuração:**
   No arquivo `main.py`, insira suas credenciais e o termo de busca:
   ```python
   TERMO_PESQUISA = "seu termo de pesquisa"
   EMAIL_REMETENTE = "seu-email@gmail.com"
   SENHA_APP = "sua-senha-de-app"
   ```

4. **Execução:**
   ```bash
   python main.py
   ```

## 📄 Licença
Este projeto está sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
