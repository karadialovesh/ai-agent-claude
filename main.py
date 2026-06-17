from fastapi import FastAPI
from pydantic import BaseModel

from agent import run_agent

app = FastAPI()

class Query(BaseModel):
    message: str

@app.post("/chat")
def chat(query: Query):

    try:

        response = run_agent(query.message)

        return {
            "success": True,
            "response": response
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }
@app.get("/")
def health():
    return {"status": "running"}