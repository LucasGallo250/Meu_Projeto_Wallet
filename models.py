from pydantic import BaseModel, Field
from typing import Optional

class Operacao(BaseModel):
    valor: float = Field(gt=0, description="Valor deve ser maior que zero")
    descricao: Optional[str] = Field(default="Sem descrição", description="Descrição da operação")
