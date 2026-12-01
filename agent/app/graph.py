"""Grafo LangGraph e adaptador do contrato HTTP."""
from langgraph.graph import END, START, StateGraph

from app.nodes.boleto import boleto
from app.nodes.faq_rag import faq_rag
from app.nodes.fora_de_escopo import fora_de_escopo
from app.nodes.humano import humano
from app.nodes.pedido_estoque import pedido_estoque
from app.nodes.router import router
from app.schemas import ChatRequest, ChatResponse
from app.state import Estado


def construir_grafo():
    grafo = StateGraph(Estado)
    grafo.add_node("router", router)
    grafo.add_node("faq", faq_rag)
    grafo.add_node("pedido_estoque", pedido_estoque)
    grafo.add_node("fora_de_escopo", fora_de_escopo)
    grafo.add_node("humano", humano)
    grafo.add_node("boleto", boleto)
    grafo.add_edge(START, "router")
    grafo.add_conditional_edges(
        "router",
        lambda estado: estado.get("rota", "fora_de_escopo"),
        {
            "faq": "faq",
            "pedido_estoque": "pedido_estoque",
            "fora_de_escopo": "fora_de_escopo",
            "humano": "humano",
            "boleto": "boleto",
        },
    )
    for destino in ("faq", "pedido_estoque", "fora_de_escopo", "humano", "boleto"):
        grafo.add_edge(destino, END)
    return grafo.compile()


def responder(req: ChatRequest) -> ChatResponse:
    estado_inicial: Estado = {
        "mensagem": req.mensagem,
        "historico": [item.model_dump() for item in req.historico],
        "anexo": req.anexo.model_dump() if req.anexo is not None else None,
    }
    resultado = construir_grafo().invoke(estado_inicial)
    return ChatResponse(
        resposta=resultado.get("resposta", ""),
        fontes=resultado.get("fontes", []),
        rota=resultado.get("rota", "fora_de_escopo"),
    )
