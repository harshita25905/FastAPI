from fastapi import FastAPI,Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

app = FastAPI()

#Limiter setup
limiter = Limiter(key_func=get_remote_address) #get_remote_address will keep track of every user's specific api
app.state.limiter = limiter

#Error handle
@app.exception_handler(RateLimitExceeded)
def rat_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code = 429, #429 is for too many requests
        content={
            "detail":"Too many requests"
        }
    )

#Rate limiter API
@app.get("/data")
@limiter.limit("5/minute")
def get_data(request: Request):
    return{
        "message":"Success"
    }

