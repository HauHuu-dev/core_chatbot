def route_logic(state):
    if state.policy_query == state.market_query == state.theory_query == "NONE":
        return "generator"

    nodes = []
    if state.policy_query != "NONE":
        nodes.append("policy_node")
    if state.market_query != "NONE":
        nodes.append("market_node")
    if state.theory_query != "NONE":
        nodes.append("theory_node")
    return nodes
