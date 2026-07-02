from fastapi import FastAPI, Depends, Header, HTTPException

app = FastAPI()


#Authorisation
def verify_token(token:str = Header(None)):
    if token != "my secret token":
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return {
        "user":"Authorised user"
    }

@app.get("/secure-data")
def secure_data(user = Depends(verify_token)): 
    return {
        "message":"Secure data accessed",
        "user":user
    }

#Dependency injection

# def common_logic():
#     return {
#         "message":"Common Logic execcuted"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)): #dependency injection
#     return data


#reusable logic

# def get_current_user():
#     return {
#         "user":"guest"
#     }

# @app.get("/profile")
# def profile(user = Depends(get_current_user)):
#     return user
# @app.get("/dashboard")
# def dashboard(user = Depends(get_current_user)):
#     return user



