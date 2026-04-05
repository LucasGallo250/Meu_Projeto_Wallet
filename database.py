import json
from pathlib import Path

class Carteira:
    def __init__(self):
        self.saldo = 0.0
        self.historico = []
        self.arquivo = Path("carteira.json")
        self._carregar()

    def _salvar(self):
        dados = {"saldo": self.saldo, "historico": self.historico}
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    def _carregar(self):
        if self.arquivo.exists():
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
                self.saldo = dados.get("saldo", 0.0)
                self.historico = dados.get("historico", [])

    def adicionar(self, valor: float, descricao: str):
        self.saldo += valor
        self.historico.append({"tipo": "entrada", "valor": valor, "descricao": descricao})
        self._salvar()
        return {"mensagem": "Dinheiro adicionado!", "saldo_atual": self.saldo}

    def retirar(self, valor: float, descricao: str):
        if valor > self.saldo:
            return {"erro": "Saldo insuficiente"}
        self.saldo -= valor
        self.historico.append({"tipo": "saida", "valor": valor, "descricao": descricao})
        self._salvar()
        return {"mensagem": "Dinheiro retirado!", "saldo_atual": self.saldo}

    def filtrar(self, tipo: str):
        return [t for t in self.historico if t["tipo"] == tipo]

    def limpar(self):
        self.historico = []
        self._salvar()
