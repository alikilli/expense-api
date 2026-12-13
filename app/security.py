import os
from datetime import datetime, timedelta, timezone
import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

# loads the values from the .env file
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set, check your .env file")

ALGORITHM = "HS256"
TOKEN_MINUTES = 30

# sets up the hasher, it uses argon2 by default
password_hasher = PasswordHash.recommended()


# turns a normal password into a hash we can store
def hash_password(password):
    return password_hasher.hash(password)


# checks a typed password against the stored hash, gives True or False
def verify_password(password, hashed):
    return password_hasher.verify(password, hashed)


# makes a token with the user id and an expiry time
def create_token(user_id):
    expires = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTES)
    payload = {"sub": str(user_id), "exp": expires}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# reads a token, gives back the user id or None if its bad or expired
def read_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None
