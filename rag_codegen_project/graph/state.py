from typing import TypedDict, Optional


class GraphState(TypedDict, total=False):
    query: str
    session_id: str
    intent: str
    context: str
    history: str
    answer: str