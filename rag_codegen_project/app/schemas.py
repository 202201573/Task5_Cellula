from pydantic import BaseModel


class QueryRequest(BaseModel):
    query: str
    session_id: str = "default"


class QueryResponse(BaseModel):
    intent: str
    context: str
    history: str
    answer: str