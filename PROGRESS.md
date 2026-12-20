# My Progress Log

## 11/12/2026
## Built
Setup WSL, VS code, Git and a Python venv. Made a FastAPI "hello" endpoint, a public GitHub repo, README, MIT license and .env.example.

## What went wrong
Ubuntu needed python3-venv installed. I had struggle with my Port 8000 , where the web browser was unable to find.

## Learned
A virtual environment keeps this projects packages separate. `@app.get("/")` links a URL and HTTP method to a Python function, and FastAPI turns the returned dictionary into JSON. "Address already in use" means another process is already listening on that port, here an old copy of my server.

## Next
M1, data models and authentication.


## 13/12/2026
## Built
User table with SQLModel and SQLite, '/register' with argon2 password hashing, '/login' returning a JWT, protected '/me', and transaction CRUD where every user can only see their own data.

## Went wrong
Some files ended up in the wrong folder and the import also failed. An old browser version was still running when trying to open an updated one, showing old code.

## Learned
. Passwords are hashed with a random salt, so any identical passwords give different hashes  and the original can't be recovered. 
. A JWT signed with 'SECRET_KEY' and has an expiry. Anyone with this key can forge a login.
. 'user_id' comes from the token not request body, so no one can create data in place of someone else.
. Returning 404 for other peoples transactions stops strangers learning what ids exist.

## Next 
M2, tests for login failures, expired tokens and cross-user access.

## 13/ 12/ 2026 (yes still the same day)
## Built
21 pytests, in auth and transactions using a fresh in memory database for every test.

## Went wrong
Nothing! :)

## Learned
I removed the ownership check on purpose and then 3 tests failed. This proved that the tests would catch a real security bug.

## M3 (docker)

## 14/12/2026
## Built
Dockerfile, .dockerignore, docker-compose.yml with API and Postgres, Postgres volume, healthcheck.

## Went wrong
The Dockerfile was in app/ so the build couldn't find it. Container crashed with "unable to open database file" because the non root user couldn't write the SQLite file. Fixed it by switching to Postgres in Compose.

## Learned
 The data inside a container is lost when a container is deleted, so the database needs a volume.

 ## Next
 finish M3 checkpoint then next M4.

 ## 14/12/2026
 ## Built
 GitHub actions workflow (.github/workflows/ci.yml) , that will run on every push. It will install dependencies, runs ruff, runs pytests and build the docker image. Also the CI badge is in the README now.

 ## Went wrong
 Ruff found 38 errors on the first run. 23 were fixed automatically, as most were unused imports. the other 15 were B008 warnings, which were false alarms for FastAPI's depends , so i ignored that rule for app/ in ruff.toml. my first push also got rejected because github has a commit i didn't have locally. i fixed this with git pull --rebase.

 ## Learned
 CI starts from a clean machine each time, so it catches things that only work on my computer. it will warn me, but won't push unless branch protection is on.

 ## Next
M5, deployment

## 15/12/2026
## Built
Deployed the dockerised FastAPI application with a managed PostgreSQL on Render

## Went wrong
 The second test user failed authentication with HTTP 401. I resolved this by registering a fresh new test account.

 ## Learned
 Figured out how to verify a live API using curl, HTTP status codes and JWT authentication

 ## Next
 M6 and security hardening 

 ## 20/12/2026
 ## Built
I added a health endpoint, request logging with unique IDs, Prometheus metrics protected by an API key, login rate limiting CORS and security headers. Also I added pip audit to github actions and now I have 34 passing tests.

## Went Wrong
Kept getting a 404 when testing health endpoint and realised I didn't save the file. I also ran into the same port 8000 issue again because I already had the server running in another terminal.

## Learned
Middleware lets me run code before and after a request is processed. I also learnt how to simulate time passing using pytest monkeypatch so I could test my 60 second rate limit without needing to wait a minute each time. I had to reset the login attempts between tests as well so they didn't affect each other.

## Next
M7, final documentation, architecture diagram and project review

## Built
Finished the README with an architecture diagram, instructions on how to run the API locally, testing and limitations. I also cleaned up the repo and completed the final deployment checks.

## Went Wrong
I found some empty files and an old copy of database.py in the wrong folder. Also I noticed pip audit was only running locally and hadnt actually beem added to github actions, so I fixed that.

## Learned
Passing tests locally doesnt necessarily mean everything will work when deployed. I also learnt how to check HTTP secuirty headers and CORS restrictions using curl

## Next
To start my second project hopefully!