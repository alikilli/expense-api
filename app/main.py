from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from prometheus_fastapi_instrumentator import Instrumentator
from sqlmodel import Session, select

from app.cors import configure_cors
from app.database import create_db_and_tables, get_session
from app.metrics import require_metrics_key
from app.middleware import log_requests
from app.models import (
    Token,
    Transaction,
    TransactionCreate,
    TransactionPublic,
    TransactionUpdate,
    User,
    UserCreate,
    UserPublic,
)
from app.rate_limit import limit_login
from app.security import create_token, hash_password, read_token, verify_password
from app.security_headers import add_security_headers


# runs once when the server starts, makes the tables
@asynccontextmanager
async def lifespan(app):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.middleware("http")(log_requests)
configure_cors(app)
app.middleware("http")(add_security_headers)
Instrumentator(
    excluded_handlers=["/metrics"], should_ignore_untemplated=True
).instrument(app).expose(
    app, include_in_schema=False, dependencies=[Depends(require_metrics_key)]
)

# tells fastapi where to get tokens from, also adds the Authorize button in /docs
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# works out who is logged in from the token, used by protected endpoints
def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session),
):
    user_id = read_token(token)
    user = session.get(User, user_id) if user_id is not None else None
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


@app.get("/")
def hello():
    return {"message": "hello"}


@app.post("/register", response_model=UserPublic, status_code=201)
def register(user_in: UserCreate, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == user_in.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(email=user_in.email, hashed_password=hash_password(user_in.password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


# the form field is called username but we use it for the email
@app.post("/login", response_model=Token, dependencies=[Depends(limit_login)])
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session),
):
    user = session.exec(select(User).where(User.email == form.username)).first()
    # same error for wrong email and wrong password
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Wrong email or password")
    return Token(access_token=create_token(user.id), token_type="bearer")


# protected, only works with a valid token
@app.get("/me", response_model=UserPublic)
def me(current_user: User = Depends(get_current_user)):
    return current_user


# finds a transaction only if it belongs to the logged in user
def get_own_transaction(transaction_id, user, session):
    transaction = session.get(Transaction, transaction_id)
    # 404 for both missing and someone elses, so we dont reveal which ids exist
    if transaction is None or transaction.user_id != user.id:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction


# user_id comes from the token, never from the request body
@app.post("/transactions", response_model=TransactionPublic, status_code=201)
def create_transaction(
    data: TransactionCreate,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    transaction = Transaction(**data.model_dump(), user_id=user.id)
    session.add(transaction)
    session.commit()
    session.refresh(transaction)
    return transaction


# only returns this users transactions
@app.get("/transactions", response_model=list[TransactionPublic])
def list_transactions(
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    query = select(Transaction).where(Transaction.user_id == user.id)
    return session.exec(query).all()


@app.get("/transactions/{transaction_id}", response_model=TransactionPublic)
def get_transaction(
    transaction_id: int,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    return get_own_transaction(transaction_id, user, session)


# exclude_unset means only the fields the user sent get changed
@app.patch("/transactions/{transaction_id}", response_model=TransactionPublic)
def update_transaction(
    transaction_id: int,
    data: TransactionUpdate,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    transaction = get_own_transaction(transaction_id, user, session)
    transaction.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(transaction)
    session.commit()
    session.refresh(transaction)
    return transaction


@app.delete("/transactions/{transaction_id}", status_code=204)
def delete_transaction(
    transaction_id: int,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    transaction = get_own_transaction(transaction_id, user, session)
    session.delete(transaction)
    session.commit()


# checks if the api is running
@app.get("/health")
def health():
    return {"status": "healthy"}
