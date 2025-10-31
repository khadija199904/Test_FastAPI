from fastapi import FastAPI , path, Query , Body
from enum import Enum
from pydantic import BaseModel
app = FastAPI()

# first endpoint/
@app.get("/")
def root():
    return{"message":"hello world"}

@app.post("/")
def post():
    return {"message": "this is a request"}

@app.get("/users")
def list_users():
    return{"message": "this is users list"}
@app.get("/users/1", include_in_schema=False)
def admin_user():
    return{"message":"this is the admin portral"}

@app.get("/users/{user_id}")
def get_user(user_id : int):
    return{"user id ": user_id}


class userlist(str,Enum):
    admin = 1
    manager = 2
    user = 3
@app.get("/{user_type}/{user_id}")
def get_user_type(user_type : userlist ,user_id) :
    return{"user": {user_type.name,user_id}}


