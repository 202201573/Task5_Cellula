from graph.state import GraphState
from rag.retriever import retrieve_similar_tasks, format_context
from rag.generator import generate_with_context, explain_with_context
from rag.memory import add_message, get_history


def format_history(history):
    if not history:
        return "No previous conversation."

    parts = []
    for msg in history:
        parts.append(f"{msg['role'].upper()}: {msg['content']}")
    return "\n".join(parts)


# ENTRY NODE
def entry_node(state: GraphState) -> GraphState:
    session_id = state["session_id"]
    query = state["query"]

    add_message(session_id, "user", query)

    history = get_history(session_id)
    history_text = format_history(history)

    return {
        **state,
        "history": history_text,
    }


# ROUTING NODE
def routing_node(state: GraphState) -> GraphState:
    q = state["query"].lower()

    explain_words = ["explain", "what is", "how", "why", "describe"]
    generate_words = ["write", "implement", "create", "build", "code", "function"]

    if any(word in q for word in explain_words):
        intent = "explain"
    elif any(word in q for word in generate_words):
        intent = "generate"
    else:
        intent = "explain"

    return {
        **state,
        "intent": intent,
    }


# RETRIEVE NODE
def retrieve_node(state: GraphState) -> GraphState:
    results = retrieve_similar_tasks(state["query"], k=1)
    context = format_context(results)

    return {
        **state,
        "context": context,
    }


# GENERATE NODE
def generate_node(state: GraphState) -> GraphState:
    answer = generate_with_context(
        state["query"],
        state.get("context", "")
    )

    add_message(state["session_id"], "assistant", answer)

    return {
        **state,
        "answer": answer,
    }


# EXPLAIN NODE
def explain_node(state: GraphState) -> GraphState:
    answer = explain_with_context(
        state["query"],
        state.get("context", "")
    )

    add_message(state["session_id"], "assistant", answer)

    return {
        **state,
        "answer": answer,
    }


# FINAL NODE
def response_node(state: GraphState) -> GraphState:
    return state