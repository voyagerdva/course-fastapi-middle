# App.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Annotated, List

APP_NAME = "calc-service"
API_PREFIX = "/calc"

# ✅ Pydantic v2: ограничения описываются через Field()
class SumRequest(BaseModel):
    requestId: str = Field(..., min_length=1, description="Клиентский идентификатор запроса")
    numbers: Annotated[List[float], Field(min_length=1, description="Список чисел, длина >= 1")]

class SumResponse(BaseModel):
    requestId: str
    total: float
    count: int

app = FastAPI(title=APP_NAME)

@app.post(f"{API_PREFIX}/sum", response_model=SumResponse, status_code=200)
async def computeSum(payload: SumRequest):
    try:
        total = float(sum(payload.numbers))
        result = SumResponse(
            requestId=payload.requestId,
            total=total,
            count=len(payload.numbers)
        )
        return result
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"computationError: {exc}")
