from langgraph.graph import StateGraph, END
from graph.state import GraphState
from graph.nodes import (
    entry_node,
    routing_node,
    retrieve_node,
    generate_node,
    explain_node,
    response_node,
)


def decide_next(state: GraphState) -> str:
    return state["intent"]


def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("entry", entry_node)
    graph.add_node("route", routing_node)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("generate", generate_node)
    graph.add_node("explain", explain_node)
    graph.add_node("response", response_node)

    graph.set_entry_point("entry")

    graph.add_edge("entry", "route")
    graph.add_edge("route", "retrieve")

    graph.add_conditional_edges(
        "retrieve",
        decide_next,
        {
            "generate": "generate",
            "explain": "explain",
        },
    )

    graph.add_edge("generate", "response")
    graph.add_edge("explain", "response")
    graph.add_edge("response", END)

    return graph.compile()