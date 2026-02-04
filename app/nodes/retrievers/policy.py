def policy_node(state, vector):
    if state.policy_query == "NONE":
        return {"policy_docs": []}

    docs = vector.search("policy_chunks", state.policy_query)
    for d in docs:
        d.metadata["source_type"] = "PHÁP LÝ"
    return {"policy_docs": docs}
