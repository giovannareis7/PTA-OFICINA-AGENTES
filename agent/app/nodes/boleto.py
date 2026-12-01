"""Resposta provisoria da rota de boleto."""
from app.state import Estado


def boleto(estado: Estado) -> dict:
    return {"resposta": "Recebi o PDF do boleto. Em breve um atendente vai verificar o documento.", "fontes": []}
