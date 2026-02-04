# app/graph/build_graph.py
from langgraph.graph import StateGraph, END

from app.nodes.query_generator import query_generator_node
from app.nodes.retrievers.policy import policy_node
from app.nodes.retrievers.market import market_node
from app.nodes.retrievers.theory import theory_node
from app.nodes.reranker import rerank_node
from app.nodes.generator import generator_node
from app.graph.routes import route_logic
from app.graph.state import AgentState


def build_graph(llm, vector, reranker):
    graph = StateGraph(AgentState)

    graph.add_node(
        "query_gen",
        lambda state: query_generator_node(state, llm),
    )
    graph.add_node(
        "policy_node",
        lambda state: policy_node(state, vector),
    )
    graph.add_node(
        "market_node",
        lambda state: market_node(state, vector),
    )
    graph.add_node(
        "theory_node",
        lambda state: theory_node(state, vector),
    )
    graph.add_node(
        "reranker",
        lambda state: rerank_node(state, reranker),
    )
    graph.add_node(
        "generator",
        lambda state: generator_node(state, llm),
    )

    graph.set_entry_point("query_gen")

    graph.add_conditional_edges(
        "query_gen",
        route_logic,
        {
            "policy_node": "policy_node",
            "market_node": "market_node",
            "theory_node": "theory_node",
            "generator": "generator",
        },
    )

    graph.add_edge("policy_node", "reranker")
    graph.add_edge("market_node", "reranker")
    graph.add_edge("theory_node", "reranker")
    graph.add_edge("reranker", "generator")
    graph.add_edge("generator", END)

    return graph.compile()
