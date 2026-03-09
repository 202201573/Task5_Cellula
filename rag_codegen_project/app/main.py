from fastapi import FastAPI
from app.schemas import QueryRequest, QueryResponse
from graph.builder import build_graph
from rag.memory import clear_history

app = FastAPI(title="RAG Code Assistant with LangGraph")

assistant_graph = build_graph()


@app.get("/")
def root():
    return {"message": "RAG Code Assistant with LangGraph is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    result = assistant_graph.invoke({
        "query": req.query,
        "session_id": req.session_id,
    })

    return QueryResponse(
        intent=result.get("intent", ""),
        context=result.get("context", ""),
        history=result.get("history", ""),
        answer=result.get("answer", ""),
    )


@app.post("/clear_memory")
def clear(req: QueryRequest):
    clear_history(req.session_id)
    return {"message": f"Memory cleared for session '{req.session_id}'"}