from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:admin@localhost/blogdb"

engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(bind = engine)

Base = declarative_base()