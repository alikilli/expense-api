import os

from sqlmodel import SQLModel, create_engine

# reads the db location from the environment and then falls back to a local file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)