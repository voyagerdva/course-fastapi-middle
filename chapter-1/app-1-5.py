# app-1-5.py
from fastapi import FastAPI, Request
from loguru import logger
import uvicorn

app = FastAPI()

@app.middleware("http")
async def log_all(request: Request, callNext):
    logger.info(f"1) Пришёл запрос: {request.method} {request.url}")
    response = await callNext(request)
    logger.info("5) Ответ сформирован и отправляется клиенту")
    return response

@app.post("/sum")
async def sumNumbers(payload: dict):
    logger.info("3) Внутри endpoint-а")
    return {"result": sum(payload["numbers"])}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
