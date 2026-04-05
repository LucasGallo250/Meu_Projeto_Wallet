from fastapi import FastAPI
from models import Operacao
from database import Carteira

app = FastAPI(title="Carteira Digital Avançada")

carteira = Carteira()

@app.post("/adicionar")
def adicionar_dinheiro(op: Operacao):
    return carteira.adicionar(op.valor, op.descricao)

@app.post("/retirar")
def retirar_dinheiro(op: Operacao):
    return carteira.retirar(op.valor, op.descricao)

@app.get("/saldo")
def ver_saldo():
    return {"saldo_atual": carteira.saldo}

@app.get("/historico")
def ver_historico(tipo: str = None):
    if tipo:
        return {"transacoes": carteira.filtrar(tipo)}
    return {"transacoes": carteira.historico}

@app.delete("/limpar")
def limpar_historico():
    carteira.limpar()
    return {"mensagem": "Histórico apagado com sucesso!"}
