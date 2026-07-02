# environment variables
# 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# import os
# from dotenv import load_dotenv
from config import settings

app = FastAPI()

# load_dotenv()

#Allowed origin(Front-end URL)
# origins= os.getenv("ORIGINS")
origins = settings.origins
# SECRET_KEY = os.getenv("SECRET_KEY")
# DB_URL = os.getenv("DB_URL")


app.add_middleware(
    CORSMiddleware,
    allow_origins = origins, #which frontend api is being accessed.
    allow_credentials = True,
    allow_methods = ["*"], #get, put,post ,delete
    allow_headers= ["*"]
)

@app.get("/")
def home():
    return {
        "message":"CORS enable API"
    }