from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi import HTTPException

from agent import run_agent

app = FastAPI(
    title = "Bangladesh Government Service Assistant",
    description="AI-powered Government Service Assistant",
    version="1.0.0"
)


# Request Schema
class QuistionRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000
    )


# Home Route
@app.get("/")
def home():
    return {
        "message": "Government Service Assistant API is running"
    }


# Ask Quistion 
@app.post("/ask")
def ask_question(request: QuistionRequest):

    try:
        result = run_agent(request.question)

        return {
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
