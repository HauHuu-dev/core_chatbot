from app.graph.state import AgentState
from app.services.vectorstores import VectorStoreService


def market_node(state: AgentState, vector_service: VectorStoreService):
    query = state.market_query

    if query == "NONE":
        return {"market_docs": []}

    docs = vector_service.search("market", query)

    for d in docs:
        d.metadata["source_type"] = "THỊ TRƯỜNG"

    return {"market_docs": docs}
