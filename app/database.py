import os

from sqlmodel import Session, SQLModel, create_engine

# reads the db location from the environment, falls back to a local file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

engine = create_engine(DATABASE_URL)


# makes a table for every model sqlmodel knows about
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# gives each request its own db session, closes it after
def get_session():
    with Session(engine) as session:
        yield session
