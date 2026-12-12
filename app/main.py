from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from app.database import create_db_and_tables, get_session
from app.models import User, UserCreate, UserPublic
from app.security import hash_password


# runs once when the server starts, makes the tables
@asynccontextmanager
async def lifespan(app):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def hello():
    return {"message": "hello"}


# makes a new user, response_model strips anything not in UserPublic
@app.post("/register", response_model=UserPublic, status_code=201)
def register(user_in: UserCreate, session: Session = Depends(get_session)):
    # check if the email is already taken
    existing = session.exec(select(User).where(User.email == user_in.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # only the hash gets stored, never the real password
    user = User(email=user_in.email, hashed_password=hash_password(user_in.password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return user