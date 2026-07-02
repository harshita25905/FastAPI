from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class UserRespose(BaseModel): #Response model(only this will be showed on the frontend)
    name:str                  #Hides sensitive data
    age:int

@app.get("/user",response_model=UserRespose)
def get_user():
    return {
        "name":"Harshita",
        "age":20,
        "password":"123456"
    }

