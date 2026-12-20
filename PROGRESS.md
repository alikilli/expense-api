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

## 13/ 12/ 2026 (yes still the same day)
## Built
21 pytests, in auth and transactions using a fresh in memory database for every test.

## Went wrong
Nothing! :)

## Learned
I removed the ownership check on purpose and then 3 tests failed. This prpved that the tests would catch a real security bug.

## M3 (docker)

## 14/12/2026
## Built
Dockerfile, .dockerignore, docker-commpose.yml with API and Postgres, Postgres volume, healtcheck.

## Went wrong
The Dockerfile was in app/ so the build couldnt find it. Container crashed with "unable to open database file" becuase the non root use couldnt write the SQLite file. Fixed it by switching to Postgres in Compose.

## Learned
 The data inside a container is lost when a container is deleted, so the database needs a volume.

 ## Next
 finish M3 checkpoint then next M4.

 ## 14/12/2026
 ## Built
 GitHub actions workflow (.github/workflows/ci.yml) , that will run on every push. It will install dependencies, runs ruff, runs pytests and build the docker image. Also the CI badge is in the README now.

 ## Went wrong
 ruff found 38 errors on the first run. 23 were fixed automatically, as most were unused imports. the other 15 were B008 warnings, which were flase alarms for FastAPI's depends , so i ignored that rule for app/ in ruff.toml. my first push also got rejected beacuse github has a commit i didnt have locally. i fixed this with git pull --rebase.

 ## Learned
 CI starts from a clean machine each time, so it catches things that only work on my computer. it will warn me, but wont push unless branch protection is on.

 ## Next
M5, deployment

## 15/12/2026
## Built
Deployed the dockerised FastAPI application with a managed PostgrqAQL on Render

## Went wrong
 The second test user failed authentication with HTTP 401. I resolved this by registering a fresh new test account.

 ## Learned
 Figured out how to verify a live API using curl, HTTP status codes and JWT authentication

 ## Next
 M6 and security hardening 
## M6 - Observability and security hardening
Date: 20/12/2026

### Achievements
- implemented and verified a live health endpoint
- added structured JSON request logging
- implemented unique request IDs and latency tracking
- integrated Prometheus metrics
- protected metrics using a dedicated monitoring API key
- implemented thread-safe sliding-window login rate limiting
- configured restrictive CORS policies
- added HTTP security headers
- integrated dependency vulnerability scanning into CI
- reached 34 passing automated tests
- dependency audit reported no known vulnerabilities

### Technical skills developed
- middleware architecture
- application observability
- monitoring and metrics
- thread safety and shared state
- defensive programming
- API security hardening
- automated security scanning

### Known limitations
- rate limiting is stored in memory
- health endpoint does not check database connectivity
- JWT revocation is not implemented
- database migrations are not implemented
- production proxy and security header verification remain outstanding
- latest CI workflow result requires confirmation
