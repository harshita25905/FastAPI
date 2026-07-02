from fastapi import FastAPI
import sqlite3

app = FastAPI()
conn = sqlite3.connect("test.db",check_same_thread=False)

cursor = conn.cursor() #sql will run

#query will run
cursor.execute(""" 
CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY,
        title TEXT,
        completed TEXT
    )                
""")

conn.commit() #save query in db

@app.get("/")
def home():
    return{
        "message":"SQLite connected fine"
    }