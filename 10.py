#Status Code
from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.post("/create_user",status_code = status.HTTP_201_CREATED) #status 200 is to get data
def create_user():
    return {
        "message":"User Created"
    }


@app.get("/user")
def get_users():
    return{
        "status":"Success",
        "message":"USer Fetched",
        "data":{
            "name":"Harshita",
            "age":20
        }
    }
#Basic error handling
@app.get("/users/{user_id}")
def get_user(user_id:int):
    if user_id !=1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return {
        "id":1,
        "name":"Harshita"
    }