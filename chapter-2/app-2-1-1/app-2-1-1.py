from fastapi import FastAPI
import uvicorn

from ItemsController import router as itemsRouter


app = FastAPI()


app.include_router(itemsRouter, prefix="/api")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
