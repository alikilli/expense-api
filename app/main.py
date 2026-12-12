from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import create_db_and_tables
from app import models  
# imported so SQLModel knows the User table exists


@asynccontextmanager
async def lifespan(app):
# runs once when the server starts

    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def hello():
    return {"message": "hello"}