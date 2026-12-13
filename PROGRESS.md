# My Progress Log

## 11/12/2026
## Built
Setup WSL, VS code, Git and a Python venv. Made a FastAPI "hello" endpoint, a public GitHub rep, README, MIT license and .env.example.

## What went wrong
Ubuntu needed python3-venv installed. I had struggle with my Port 8000 , where the web browser was unable to find.

## Learned
A virtual environment keeps this projects packages separate. `@app.get("/")` links a URL and HTTP method to a Python function, and FastAPI turns the returned dictionary into JSON. "Address already in use" means another process is already listening on that port, here an old copy of my server.

## Next
M1, data models and authentication.


## 13/12/2026
## Built
User table with SQLModel and SQLite, '/register' with argon2 password hashing, '/login' returning a JWT, protected '/me', and transaction CRUD where eevry user can only see their own data.

## Went wrong
Some files ended up in the wrong folder and the import also failed. An old browser version was still running ehrn trying to open an updated one, showing old code.

## Learned
. Passwords are hashed with a random salt, so any identical passwords give different hasjes  and the origninal cant be recovered. 
. A JWT signed with 'SECRET_KEY' and has an expiry. Anyone with this key can forge a login.
. 'user_id' comes from th token not request body, so no one can create data in place of someone else.
. Returning 404 for other peoples transactions stops strangers learning what ids exist.

## Next 
M2, tests for login failures, epired tokens and cross-user access.