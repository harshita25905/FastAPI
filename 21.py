#CORS -- Cross origin resource sharing
# how to connect frontend with backend
#CORS is a browser security rule, if frontend and backend are working on different ports,
# then browser keeps it blocked until permission is allowed from the backend to connect.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#Allowed origin(Front-end URL)
origin = [
    "http://localhost:5173"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins = origin, #which frontend api is being accessed.
    allow_credentials = True,
    allow_methods = ["*"], #get, put,post ,delete
    allow_headers= ["*"]
)

@app.get("/")
def home():
    return {
        "message":"CORS enable API"
    }