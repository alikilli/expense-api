import os

from sqlmodel import Session, SQLModel, create_engine

# reads the db location from the environment, falls back to a local file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

# render gives postgres:// but sqlalchemy needs the driver named
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+psycopg://", 1)
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg://", 1)

engine = create_engine(DATABASE_URL)


# makes a table for every model sqlmodel knows about
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# gives each request its own db session, closes it after
def get_session():
    with Session(engine) as session:
        yield session
