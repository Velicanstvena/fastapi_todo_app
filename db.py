from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends


# SQLALCHEMY_DATABASE_URL = 'sqlite:///todos.db'
DATABASE_URL = "postgresql://postgres:softuni@localhost:5432/todo_app"

# engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}) # SQLite ONLY
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Dependency function to provide a database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


database = Annotated[Session, Depends(get_db)]