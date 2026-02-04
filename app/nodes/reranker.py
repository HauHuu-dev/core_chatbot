def rerank_node(state, reranker):
    docs = state.policy_docs + state.market_docs + state.theory_docs
    if not docs:
        return {"final_context": []}
    return {"final_context": reranker.rerank(state.question, docs)}
