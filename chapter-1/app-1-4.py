from fastapi import FastAPI          # FastAPI — фреймворк, создающий ASGI-приложение
import time                          # time.sleep — блокирующая задержка (без async/await)
import asyncio                       # asyncio.sleep — асинхронная задержка (await)
import uvicorn                       # uvicorn.run(...) — программный запуск ASGI-сервера

# создаём объект приложения FastAPI
app = FastAPI()


@app.get("/sync")
def syncHandler():
    """
    Синхронный обработчик.
    FastAPI будет вызывать его через ThreadPoolExecutor,
    чтобы не блокировать event loop.
    """
    time.sleep(5)                    # блокирующая пауза 2 секунды
    return {"message": "sync ok"}


@app.get("/async")
async def asyncHandler():
    """
    Асинхронный обработчик.
    Выполняется прямо в event loop, await не блокирует цикл.
    """
    await asyncio.sleep(5)           # неблокирующая пауза 2 секунды
    return {"message": "async ok"}


if __name__ == "__main__":
    # Этот блок выполнится, только если файл запускается как скрипт:
    # Ctrl+F10 в PyCharm → python AppAsyncSync.py
    #
    # Здесь мы программно поднимаем Uvicorn, передавая ему готовый объект app.
    uvicorn.run(
        app,                         # сам ASGI-приложение-объект
        host="0.0.0.0",              # слушаем все интерфейсы
        port=8000,                   # порт 8000
        reload=False,                # можно включить True при разработке
        workers=1                    # один процесс, нам его достаточно
    )
