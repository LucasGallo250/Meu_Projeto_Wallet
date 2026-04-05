# 💰 Carteira Digital Avançada

Projeto autoral em FastAPI para simular uma carteira digital com persistência em arquivo JSON.

Projeto autoral desenvolvido em Python + FastAPI, como parte da trilha de estudos em desenvolvimento de APIs.
O objetivo é simular uma carteira digital com operações básicas de saldo e histórico, utilizando persistência simples em arquivo JSON.

---

# 🚀 Funcionalidades

- Adicionar dinheiro → `POST /adicionar`
- Retirar dinheiro → `POST /retirar`
- Consultar saldo atual → `GET /saldo`
- Visualizar histórico de transações → `GET /historico`
- Filtrar histórico por tipo → `GET /historico?tipo=entrada ou saida`
- Limpar histórico → `DELETE /limpar`

---

# ⚡ Como rodar o projeto
```Bash
# Clone o repositório
git clone https://github.com/LucasGallo250/Meu_Projeto_Wallet.git
cd Meu_Projeto_Wallet

# Crie ambiente virtual
python -m venv venv

# Ative o ambiente
venv\Scripts\activate.bat   # Windows
source venv/bin/activate    # Linux/Mac

# Instale dependências
pip install -r requirements.txt

# Rode o servidor
uvicorn main:app --reload

# Abra no navegador:
http://127.0.0.1:8000/docs
```

---

# 🔗 Exemplos de uso

## Adicionar dinheiro
```Json
POST /adicionar
{
  "valor": 100.0,
  "descricao": "Depósito inicial"
}
```

### Resposta
```Json
{
  "mensagem": "Dinheiro adicionado!",
  "saldo_atual": 100.0
}
```
---

## Retirar dinheiro
```Json
POST /retirar
{
  "valor": 50.0,
  "descricao": "Compra de livro"
}
```

### Resposta
```Json
{
  "mensagem": "Dinheiro retirado!",
  "saldo_atual": 50.0
}
```
---

# 📝 O que aprendi
- Criar uma API REST com FastAPI.
- Validar dados com Pydantic.
- Usar Uvicorn como servidor ASGI.
- Persistir dados simples em JSON.
- Estruturar projeto Python de forma clara e modular.
- Publicar projeto no GitHub com .gitignore adequado.
---

# 📂 Estrutura do projeto
```bash
📁 Meu_Projeto_Wallet/
      ├── main.py          # Rotas principais da API
      ├── models.py        # Modelos Pydantic para validação
      ├── database.py      # Classe Carteira com persistência em JSON
      ├── requirements.txt # Dependências do projeto
      ├── README.md        # Documentação
      ├── .gitignore       # Arquivos ignorados no Git
      └── venv/            # Ambiente virtual
```
---

## 👨‍💻 Autor

### Lucas Fernandes

Analista Contábil & Analista de Dados | Foco em Automação e BI

Com 12 anos de trajetória no Magazine Luiza, dedico minha carreira a unir o rigor da contabilidade com a agilidade da tecnologia. Atualmente, foco em transformar grandes volumes de dados brutos em inteligência estratégica, utilizando programação e ferramentas de análise para otimizar processos e garantir a precisão dos resultados.

No que eu atuo:

- 📊 **Análise & BI:** Criação de dashboards gerenciais (Power BI, Looker Studio e Tableau).
- ⚙️ **Automação:** Desenvolvimento de scripts (SQL, Python e Google Apps Scripts) para eliminação de tarefas manuais.
- 🧠 **IA & Eficiência:** Aplicação de IA Generativa para ganho de produtividade em dados.
- 💼 **Vivência Contábil:** Experiência em fechamento de Lucro Bruto e Controladoria.
- 🤟 **PCD Auditivo | Usuário de Implante Coclear** *(Me comunico oralmente com clareza; para acessibilidade, utilizo leitura labial e legendas).*

📍 Franca - SP | © 2026 Lucas Fernandes – Todos os direitos reservados

🌐 [LinkedIn](https://www.linkedin.com/in/lucas-gallo-pcd/)

📩 lucasgallo5046@gmail.com
