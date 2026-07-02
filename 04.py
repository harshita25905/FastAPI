from fastapi import FastAPI

app = FastAPI()

#Users Route
@app.get("/users")
def get_users(name: str = None): # optional parameter
    return {"Name":name}

@app.get("/products")
def get_users(limit: int = 10): # default value
    return {"limit" : limit}


#multiple query params handling
@app.get("/items")
def get_users(name: str = None, price: int = 0):
    return {
        "name":name,
        "price":price
    }