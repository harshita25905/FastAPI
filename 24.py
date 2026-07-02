#Third party API integration(backend dusre api se data fetch krta h)
#for readymade service.
# import requests (HTTP request send krne k liye)

# response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# data = response.json() (.json -- request ko python object m bnane k liye)
# print(data[:2])

from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

#Get all data
@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    return response.json()

#get single post
@app.get("/posts/{post_id}")
def get_post(post_id:int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail = "Page not found")
    return response.json()