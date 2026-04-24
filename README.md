# 🎓 Research Alert Bot (Python)

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Este é um projeto de automação desenvolvido em Python para auxiliar pesquisadores e estudantes acadêmicos. O bot realiza buscas automatizadas em repositórios científicos e envia os resultados mais recentes diretamente para o e-mail do usuário.

## 🚀 Funcionalidades

- **Web Scraping:** Extração de títulos e links de artigos acadêmicos (ex: arXiv).
- **Notificação Automática:** Envio de alertas formatados via SMTP (Gmail).
- **Filtro de Relevância:** Busca baseada em palavras-chave configuráveis.

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python
- **Bibliotecas:**
  - `BeautifulSoup4`: Para parsing de HTML e extração de dados.
  - `Requests`: Para requisições HTTP.
  - `Smtplib`: Para integração com servidores de e-mail.
  - `MIME`: Para formatação de mensagens de e-mail.

## 📋 Pré-requisitos

Antes de começar, você vai precisar:
1. Ter o Python instalado.
2. Uma conta de e-mail (Gmail recomendado) com **Senha de App** configurada.
3. Instalar as dependências do projeto:

```bash
pip install beautifulsoup4 requests
🔧 Configuração e Uso
Clone este repositório:

Bash
git clone [https://github.com/seu-usuario/research-alert-bot.git](https://github.com/seu-usuario/research-alert-bot.git)
No arquivo main.py, configure suas variáveis:

TERMO_PESQUISA: O tema que você deseja monitorar.

EMAIL_REMETENTE: Seu e-mail de envio.

SENHA_APP: Sua chave de 16 dígitos gerada no Google.

Execute o bot:

Bash
python main.py

🏗️ Melhorias Futuras (Roadmap)
[ ] Implementar um banco de dados (SQLite) para evitar o envio de artigos duplicados.

[ ] Adicionar suporte para múltiplos repositórios (SciELO, Google Scholar).

[ ] Criar uma Dockerfile para facilitar o deploy em servidores ou NAS.

[ ] Implementar notificações via Telegram API.

📄 Licença
Este projeto está sob a licença MIT - veja o arquivo LICENSE para detalhes.

Desenvolvido por Paulo Silvestre - Conecte-se comigo no LinkedIn! www.linkedin.com/in/paulosilvestree
