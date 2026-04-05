# Carteira Digital Avançada

Projeto autoral em FastAPI para simular uma carteira digital com persistência em arquivo JSON.

## Funcionalidades
- Adicionar dinheiro (`/adicionar`)
- Retirar dinheiro (`/retirar`)
- Ver saldo atual (`/saldo`)
- Ver histórico de transações (`/historico`)
- Filtrar histórico por tipo (`/historico?tipo=entrada` ou `saida`)
- Limpar histórico (`/limpar`)

## Como rodar
1. Crie ambiente virtual:
   ```bash
   python -m venv venv
   ```

2. Ative o ambiente:
- Windows: `venv\Scripts\activate.bat`
- Linux/Mac: `source venv/bin/activate`

3. Instale dependências:
```bash
   pip install -r requirements.txt
```

4. Rode o servidor:
```bash
   uvicorn main:app --reload
```
5. Acesse no navegador:
```código
   http://127.0.0.1:8000/docs
```

---

## Observações
- Os dados ficam salvos em carteira.json.
- Projeto simples e autoral, ideal para estudo.

---

### `.gitignore`
venv/
pycache/
*.pyc
carteira.json