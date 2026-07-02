#Exception handling
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

#HTTP exception is builtin tool of fastapi to easily handle exceptions in our api

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id !=1:
#         raise HTTPException(
#             status_code =404,
#             detail = "meow error"
#         )
#     return {
#         "id":1,
#         "name":"Harshita"
#     }


#Custom exception

class UserNotFoundException(Exception):
    def __init__(self, name:str): #init is a constructor
        self.name = name


#Global error handling
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request,exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exc.name} not found"
        }
    )

@app.get("/user/{name}")
def get_user(name:str):
    if name!= "Harshita":
        raise UserNotFoundException(name)
    return {
        "name":name
    }