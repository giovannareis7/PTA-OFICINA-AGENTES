"""Consulta estoque ou pedidos com tools e responde usando apenas os dados da API."""
from pathlib import Path

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage

from app.llm import modelo
from app.state import Estado
from app.tools.api_tools import consultar_estoque, consultar_pedido

SYSTEM = (Path(__file__).resolve().parents[1] / "prompts" / "system.md").read_text(encoding="utf-8")
TOOLS = {consultar_estoque.name: consultar_estoque, consultar_pedido.name: consultar_pedido}


def pedido_estoque(estado: Estado) -> dict:
    mensagens = [SystemMessage(content=SYSTEM)]
    for item in estado.get("historico", []):
        if not isinstance(item, dict):
            continue
        conteudo = item.get("conteudo", "")
        if item.get("papel") == "usuario":
            mensagens.append(HumanMessage(content=conteudo))
        elif item.get("papel") == "assistente":
            mensagens.append(AIMessage(content=conteudo))
    mensagens.append(HumanMessage(content=estado.get("mensagem", "")))

    llm = modelo().bind_tools(list(TOOLS.values()))
    fontes = []
    for _ in range(5):
        resposta = llm.invoke(mensagens)
        chamadas = getattr(resposta, "tool_calls", []) or []
        if not chamadas:
            conteudo = resposta.content
            if isinstance(conteudo, list):
                conteudo = "".join(
                    parte.get("text", "") for parte in conteudo if isinstance(parte, dict)
                )
            return {"resposta": str(conteudo), "fontes": list(dict.fromkeys(fontes))}

        mensagens.append(resposta)
        for chamada in chamadas:
            nome = chamada.get("name")
            argumentos = chamada.get("args", {})
            ferramenta = TOOLS.get(nome)
            if ferramenta is None:
                resultado = {"erro": "Tool desconhecida"}
            else:
                resultado = ferramenta.invoke(argumentos)
                if nome == "consultar_estoque":
                    fonte = "api/estoque"
                else:
                    numero = argumentos.get("numero")
                    fonte = f"api/pedidos/{numero}" if numero is not None else "api/pedidos"
                fontes.append(fonte)
            mensagens.append(ToolMessage(
                content=str(resultado),
                tool_call_id=chamada.get("id", ""),
            ))

    return {
        "resposta": "Nao consegui concluir a consulta. Nao tenho essa informacao; posso encaminhar voce a um atendente.",
        "fontes": list(dict.fromkeys(fontes)),
    }
