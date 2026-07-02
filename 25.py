#Web crawling -- kisi bhi website ka data automatic
#  extract krrna aur usko apni api m display krana.

# import requests #used to fetch http requests
# from bs4 import BeautifulSoup #used to parse html

# url = "http://example.com"

# response = requests.get(url)

# soup = BeautifulSoup(requests.text,"html.parser")

# print(soup.title.text)

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news():
    url = "https://indianexpress.com/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    title = []

    for item in soup.findAll("a",class_="article-click topblockNews__sidebarLink"):
        title.append(item.text)

    return{
        "news":title[:2]
    }