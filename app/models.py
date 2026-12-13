import datetime
from decimal import Decimal
from typing import Optional
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True)
    hashed_password: str


# a transaction row, user_id says who owns it
class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    amount: Decimal = Field(max_digits=12, decimal_places=2)
    category: str
    date: datetime.date
    note: Optional[str] = None
    user_id: int = Field(foreign_key="user.id", index=True)


# what the user sends when making a transaction, no user_id on purpose
class TransactionCreate(SQLModel):
    amount: Decimal
    category: str
    date: datetime.date
    note: Optional[str] = None


# for editing, every field is optional
class TransactionUpdate(SQLModel):
    amount: Optional[Decimal] = None
    category: Optional[str] = None
    date: Optional[datetime.date] = None
    note: Optional[str] = None


class TransactionPublic(SQLModel):
    id: int
    amount: Decimal
    category: str
    date: datetime.date
    note: Optional[str] = None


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
