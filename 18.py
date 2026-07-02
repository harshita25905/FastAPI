#authentication -- user ko verify krrna
#token - header(which hashing technique), payload(user related info), 
#  signature(which algo is being used which cryptography)
from fastapi import FastAPI, HTTPException, Depends, Header
from jose import jwt
from datetime import datetime, timedelta,timezone

app = FastAPI()

SECRET_KEY = "mykey"

ALGORITHM = "HS256" #encryption type algo (basic)

#CREATE token
def create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes= 30)
    to_encode.update({
        "exp":expire
    })
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token

#Login api (token generate)
@app.post("/login")
def login(username:str, password:str):
    if username!= "admin" or password!= "12345":
        raise HTTPException(
            status_code=404,
            detail="Invalid username and password"
        )
    token = create_token({
        "sub":username
    })
    return {
        "access_token":token
    }

#token verify
def verify_token(token:str = Header(None)):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(
            status_code= 401, 
            detail="invalid or expired token"
        )
    

#protected route
@app.get("/secure")
def secure_data(user = Depends(verify_token)):
    return {
        "message":"Secure data accessed",
        "user":user
    }