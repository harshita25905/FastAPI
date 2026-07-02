#aysnc programming -- non bloking approach by which hum bhot sare taks ek baar me execute krana.
#jab tak ek task chl rha h dusra task uske parallel m execute krana.
import time
import asyncio #we can write non blocking code using this
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def home(): #async is used to define async operation while await is used to wait for a process to complete without blocking 
    await asyncio.sleep(3)
    return{
       "messsage":"Async API" 
    }

#synchronous programming
# def task():
#     time.sleep(3)
#     return "Done"

#asynchronous programming
# async def task():
#     await asyncio.sleep(3)
#     return "Done"