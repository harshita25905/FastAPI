#SQLalchemy is an Object Relational Model(ORM) of Sqlite, for bigger applications. 
#Sqlite - manual queries ; sqlalchemy - python based queries.
#sqlite is a lightweight file based db for small applications. 
#Sqlalchemy is an ORM that maps python object with database table.
#ORM yhi hota h jo programming language ko database se map krrta h.
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from sqlalchemy import Column,Integer,String
from fastapi import FastAPI, Depends

app= FastAPI()
DATABASE_URL = "sqlite:///./test.db" #Database URL

#Engine create (DB connection)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

#session (DB operations k liye)
sessionLocal = sessionmaker(bind=engine)

#base (model k liye)
Base = declarative_base()

#Table (model)
class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index = True)
    title = Column(String)
    completed = Column(String)

#Table create
Base.metadata.create_all(bind=engine)

#Dependency (DB session provide krega)
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db: Session= Depends(get_db)):
    return{
        "message":"DB connected fine"
    }