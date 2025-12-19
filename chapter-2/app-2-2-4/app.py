# app-2-2-4\app.py

from fastapi import FastAPI
import uvicorn

from routers.items_controller import router as itemsRouter
from routers.orders_controller import router as ordersRouter
from routers.users_controller import router as usersRouter


app = FastAPI()

app.include_router(itemsRouter, prefix="/v1")
app.include_router(ordersRouter, prefix="/v1")
app.include_router(usersRouter, prefix="/v1")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
