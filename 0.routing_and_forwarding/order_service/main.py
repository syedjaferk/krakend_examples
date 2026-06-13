from fastapi import FastAPI

app = FastAPI()

orders = {1: {"order_id": 1, "user_id": 1, "product_id": 1}}


@app.get("/orders/{id}")
def order(id: int):
    return orders[id]
