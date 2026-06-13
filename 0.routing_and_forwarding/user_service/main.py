from fastapi import FastAPI, Header

app = FastAPI()

users = {
    1: {"id": 1, "name": "John", "department_id": 10},
    2: {"id": 2, "name": "Alice", "department_id": 20},
}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return users[user_id]


@app.get("/profile")
def profile(authorization: str = Header(None)):
    return {"message": "Profile", "token": authorization}


@app.get("/headers")
def headers(authorization: str = Header(None), x_tenant: str = Header(None)):
    return {"authorization": authorization, "tenant": x_tenant}
