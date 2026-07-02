#Pagination means handling large data in easiest way
from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(page:int=1,limit:int=5): #Pagination
    url = "https://news.ycombinator.com/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    title = []

    for item in soup.findAll("span",class_="titleline"):
        title.append(item.text)

    #pagination logicc
    start = (page-1)*limit
    end=start+limit

    return{
        "page":page,
        "limit":limit,
        "total":len(title),
        "data":title[start:end]
    }