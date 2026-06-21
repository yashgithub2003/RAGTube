from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.retriver.ingest_data import ingest_document, retrive
from app.llm.llm import generate_ans

router = APIRouter()


class URLRequest(BaseModel):
    url: str


class ChatRequest(BaseModel):
    query: str


@router.post("/set_retriver")
async def set_retriver(request: URLRequest):
    try:
        ingest_document(request.url)  # or await if async

        return {
            "status": "success",
            "message": "Knowledge base indexed"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to index document: {str(e)}"
        )


@router.post("/chat")
async def chat(payload: ChatRequest):

    docs = retrive(payload.query)

    answer = generate_ans(
        payload.query,
        docs
    )

    return {
        "answer": answer,
    }