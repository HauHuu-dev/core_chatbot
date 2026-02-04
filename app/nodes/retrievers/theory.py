from app.graph.state import AgentState
from app.services.vectorstores import VectorStoreService


def theory_node(state: AgentState, vector_service: VectorStoreService):
    query = state.theory_query

    if query == "NONE":
        return {"theory_docs": []}

    docs = vector_service.search("theory", query)

    for d in docs:
        d.metadata["source_type"] = "LÝ THUYẾT"

    return {"theory_docs": docs}
