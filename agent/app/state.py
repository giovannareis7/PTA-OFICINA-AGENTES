from typing import TypedDict


class Estado(TypedDict, total=False):
    mensagem: str
    historico: list[dict]
    anexo: dict | None
    rota: str
    resposta: str
    fontes: list[str]
