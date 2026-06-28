from __future__ import annotations

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agent.run_agent import SupportAgent, run_agent
from repositories.factory import get_repository

app = FastAPI(title="AI Shopping Assistant API", version="1.0")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.post("/chat", response_model=ChatResponse)
def post_chat(request: ChatRequest):
    try:
        response_text = run_agent(request.message)
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/agent")
def post_agent(request: ChatRequest):
    try:
        repository = get_repository()
        agent = SupportAgent(repository=repository)
        response = agent.handle(request.message)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/products/{product_id}")
def get_product(product_id: str):
    repository = get_repository()
    product = repository.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    repository = get_repository()
    order = repository.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
