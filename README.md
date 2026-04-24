Aqui está o seu **README.md** atualizado com base nas novas funcionalidades do código (como o sistema de histórico em arquivo de texto e a integração com o Google Scholar).

---

# 🎓 Research Alert Bot (Python)

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Este é um projeto de automação desenvolvido em Python para auxiliar pesquisadores e estudantes acadêmicos. O bot realiza buscas automatizadas no **Google Scholar** e envia os resultados mais recentes e inéditos diretamente para o e-mail do usuário.

## 🚀 Funcionalidades

- **Web Scraping:** Extração de títulos e links de artigos acadêmicos diretamente do Google Scholar.
- **Sistema de Histórico:** Utiliza um arquivo local (`enviados.txt`) como banco de dados para garantir que você nunca receba o mesmo artigo duas vezes.
- **Notificação Automática:** Envio de alertas formatados via SMTP (Gmail) com os 5 resultados mais recentes.
- **Filtro de Relevância:** Busca baseada em palavras-chave configuráveis (ex: histórias em quadrinhos afro-brasileiras).

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python
- **Bibliotecas:**
  - `BeautifulSoup4`: Para parsing de HTML e extração de dados do Google Scholar.
  - `Requests`: Para requisições HTTP e simulação de User-Agent.
  - `Smtplib`: Para conexão segura com servidores de e-mail.
  - `Os`: Para gerenciamento de arquivos e persistência de dados.

## 📋 Pré-requisitos

Antes de começar, você vai precisar:
1. Ter o Python instalado.
2. Uma conta de e-mail (Gmail recomendado) com **Senha de App** configurada (necessária para contornar a autenticação de dois fatores).
3. Instalar as dependências do projeto:

```bash
pip install beautifulsoup4 requests
```

## 🔧 Configuração e Uso

1. **Clone este repositório:**
```bash
git clone https://github.com/seu-usuario/research-alert-bot.git
```

2. **Configure suas variáveis no código:**
   - `TERMO_PESQUISA`: O tema que você deseja monitorar (ex: "pesquisa acadêmica").
   - `EMAIL_REMETENTE`: Seu e-mail que enviará as notificações.
   - `EMAIL_DESTINARIO`: O e-mail que receberá os alertas.
   - `SENHA_APP`: Sua chave de 16 dígitos gerada nas configurações de segurança do Google.

3. **Execute o bot:**
```bash
python main.py
```

*O arquivo `enviados.txt` será criado automaticamente na primeira execução para gerenciar o histórico de links.*

## 🏗️ Melhorias Futuras (Roadmap)
- [x] ~~Implementar um sistema para evitar o envio de artigos duplicados.~~ (Implementado via `.txt`)
- [ ] Migrar o histórico de `.txt` para um banco de dados (SQLite) para maior escalabilidade.
- [ ] Adicionar suporte para múltiplos repositórios (SciELO, arXiv).
- [ ] Criar uma Dockerfile para facilitar o deploy em servidores ou infraestrutura de NAS.
- [ ] Implementar notificações via Telegram API.

## 📄 Licença
Este projeto está sob a licença MIT - veja o arquivo LICENSE para detalhes.

---
**Desenvolvido por Paulo Silvestre** - Conecte-se comigo no [LinkedIn](https://www.linkedin.com/in/paulosilvestree)!
