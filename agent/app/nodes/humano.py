"""Encaminha fotos para analise de um atendente."""
from app.state import Estado


def humano(estado: Estado) -> dict:
    return {
        "resposta": "Recebi a foto. Um atendente vai analisa-la e retornar para voce.",
        "fontes": [],
    }
