from langgraph.graph import StateGraph

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("intent", lambda s: s)
    graph.add_node("rag", lambda s: s)
    graph.add_node("analysis", lambda s: s)
    graph.add_node("reasoning", lambda s: s)

    graph.set_entry_point("intent")
    graph.add_edge("intent", "rag")
    graph.add_edge("rag", "analysis")
    graph.add_edge("analysis", "reasoning")

    return graph.compile()
