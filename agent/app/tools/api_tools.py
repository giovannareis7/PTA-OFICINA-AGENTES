"""Tools de leitura para consultar estoque e pedidos pela API da loja."""
from langchain.tools import tool

from app.api_client import api_get


@tool
def consultar_estoque(
    produto: str | None = None,
    marca: str | None = None,
    cor: str | None = None,
    tamanho: str | None = None,
    estampa: str | None = None,
) -> dict:
    """Consulta o estoque da loja. Informe apenas os filtros conhecidos; todos sao opcionais."""
    return api_get("/api/estoque", {
        "produto": produto,
        "marca": marca,
        "cor": cor,
        "tamanho": tamanho,
        "estampa": estampa,
    })


@tool
def consultar_pedido(numero: int) -> dict:
    """Consulta pela API o status e os itens de um pedido usando seu numero."""
    return api_get(f"/api/pedidos/{numero}")
