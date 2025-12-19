from fastapi import APIRouter

router = APIRouter()


@router.get("/items")
def getItems():
    return {"status": "GET received"}


@router.post("/items")
def createItem(itemData: dict):
    return {"status": "POST received", "data": itemData}


@router.put("/items/{itemId}")
def replaceItem(itemId: int, itemData: dict):
    return {"status": "PUT received", "id": itemId, "data": itemData}


@router.delete("/items/{itemId}")
def deleteItem(itemId: int):
    return {"status": "DELETE received", "id": itemId}
