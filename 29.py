#Command -- "python -m venv venv" is for making virtual environment
#"venv\Scripts\activate" -- is to activate it.

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "message":"Hello form fastapi"
    }