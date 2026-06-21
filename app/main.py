from fastapi import FastAPI
from app.routes.routes import router 

app = FastAPI(title="Youtube URL RAG",version="1.0.0")

app.include_router(
    router,
    prefix="/api",
    tags=["Youtube RAG"]
)

@app.get("/")
async def root():
    return {
        "message": "Repository Analyzer API is running"
    }