from fastapi import FastAPI
from pydantic import BaseModel
from agent.graph import agent

app = FastAPI(title="Country Info AI Agent")

class Query(BaseModel):
    question: str

@app.post("/ask")
async def ask(query: Query):
    result = agent.invoke({"user_query": query.question})
    return {"answer": result["answer"], "data": result.get("api_data")}

@app.get("/health")
def health():
    return {"status": "ok"}