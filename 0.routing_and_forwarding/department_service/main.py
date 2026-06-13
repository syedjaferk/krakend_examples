from fastapi import FastAPI

app = FastAPI()

departments = {
    10: {"department_id": 10, "department_name": "Engineering"},
    20: {"department_id": 20, "department_name": "Finance"},
}


@app.get("/departments/{id}")
def department(id: int):
    return departments[id]
