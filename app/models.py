from typing import Optional
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True)
    hashed_password: str


# what the user sends when registering
class UserCreate(SQLModel):
    email: str
    password: str


# what we send back, no password in here
class UserPublic(SQLModel):
    id: int
    email: str


# what login sends back
class Token(SQLModel):
    access_token: str
    token_type: str
