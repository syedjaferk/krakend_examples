from fastapi import FastAPI

app = FastAPI()

products = {
    1: {"id": 1, "name": "Laptop", "price": 75000},
    2: {"id": 2, "name": "Mouse", "price": 1000},
}


@app.get("/products/{id}")
def product(id: int):
    return products[id]


@app.get("/search")
def search(q: str = "", page: int = 1):
    return {"query": q, "page": page}
