"""Recusa educada para assuntos que o chat nao atende."""
from app.state import Estado


def fora_de_escopo(estado: Estado) -> dict:
    return {
        "resposta": "Desculpe, nao consigo ajudar com esse assunto. Este chat pode ajudar com trocas, reclamacoes, horarios, estoque e pedidos.",
        "fontes": [],
    }
