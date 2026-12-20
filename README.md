# Expense API
![CI](https://github.com/alikilli/expense-api/actions/workflows/ci.yml/badge.svg)

## About
This is a personal expense and income tracking REST API I built during my first year studying Computer Science at the University of Nottingham.

I'd used FastAPI briefly in a hackathon before starting this project and wanted to get more comfortable with backend development. I also wanted to learn how to use Docker, PostgreSQL and GitHub Actions as I hadn't had much experience with them.

I chose an expense tracker as the idea was simple enough for me to spend more time learning how everything works behind the scenes.

This is a learning project so please only use fake data.

## What's working
* Registration and login using Argon2 password hashing and JWT authentication
* Creating, viewing, updating and deleting transactions
* Each user can only access their own transactions
* Persistent storage using PostgreSQL
* 34 automated tests using pytest
* Docker Compose to run the API and database together
* Automated testing, linting, dependency scanning and Docker builds through GitHub Actions
* Request logging and protected Prometheus metrics
* Login rate limiting, CORS and security headers

## Live deployment
[Try the API here](https://expense-api-service.onrender.com/docs)

I deployed the API on Render using Docker and a managed PostgreSQL database.

You can register an account through `/register` and then use the Authorize button in Swagger to log in. The username field is your email address.

I'm using Render's free tier so the first request might take a while and the database has a limited lifetime.

## How it works
When you register, your password is hashed using Argon2 before being stored in the database. When you log in, the API checks your password against the stored hash and gives you a JWT which expires after 30 minutes.

The API works out who's logged in from the token. For example, when creating a transaction you don't need to provide a user ID as the API already knows who the transaction belongs to.

Here's what happens when you request a transaction using a valid token.

```mermaid
sequenceDiagram
    participant C as curl
    participant A as FastAPI
    participant D as PostgreSQL
    C->>A: GET /transactions/1 with JWT
    A->>A: Verify signature and expiry
    A->>D: Find user by ID from token
    D-->>A: User
    A->>D: Find transaction 1
    D-->>A: Transaction or no result
    alt User owns the transaction
        A-->>C: 200 OK with transaction
    else Missing or belongs to someone else
        A-->>C: 404 Not Found
    end
```

I used a 404 for both missing transactions and transactions belonging to someone else so there's no way to tell from the response whether another user's transaction exists.

## Running locally
You'll need Git, Docker and Docker Compose installed.

1. Clone the repo
```bash
git clone https://github.com/alikilli/expense-api.git
cd expense-api
```

2. Copy the example environment file
```bash
cp .env.example .env
```

3. Fill in your own values in `.env`

* `SECRET_KEY` for signing JWTs
* `DB_PASSWORD` for the local PostgreSQL database
* `METRICS_API_KEY` if you want to access the metrics endpoint
* `ALLOWED_ORIGINS` if you're connecting a separate frontend

Use randomly generated secrets and never commit your `.env` file.

4. Start everything
```bash
docker compose up --build
```

5. Open http://localhost:8000/docs to try the API

To stop everything press Ctrl+C and run
```bash
docker compose down
```

Your data is kept between runs as PostgreSQL uses a named Docker volume.

## Testing
I used pytest with a fresh in memory SQLite database for each test so I could run them as many times as I wanted without affecting the actual database.

The tests cover
* Registration and login
* Valid and invalid authentication
* Transaction CRUD
* Transaction ownership
* Health checks
* Request logging
* Metrics authentication
* Login rate limiting and expiry
* CORS and security headers

To run the tests yourself using Python 3.14
```bash
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt ruff pip-audit
pytest -q
ruff check .
pip-audit -r requirements.txt
```

All 34 tests passed during my latest local test run. Ruff passed and pip-audit found no known dependency vulnerabilities.

I've also set up GitHub Actions to run these checks and build the Docker image on every push and pull request.

## Testing the deployed API
After deploying the API I tested it manually through Swagger and repeated the checks using curl in my Ubuntu terminal.

One of the things I wanted to make sure of was that users couldn't access each other's transactions just by changing the ID in the URL.

I created a transaction on one account and requested it using two different accounts. The owner received a 200 and the second account received a 404.

I also restarted the web service on Render and requested the same transaction again to check that the data was still there.

## Logging and monitoring
I added middleware which records the following for each request

* Request ID
* HTTP method
* Route
* Status code
* Time taken in milliseconds

The request ID is also returned in the response headers so I can find the corresponding request in the logs.

I added `/health` to check whether the API is running and `/metrics` to collect request counts and response times using Prometheus.

The metrics endpoint requires a separate API key. If no key is set, access is denied by default.

## What I'd improve
* Use Redis for rate limiting as the current implementation resets when the server restarts and isn't shared between workers
* Add database migrations using Alembic
* Add a way to revoke JWTs before they expire
* Add pagination and filtering for transactions
* Let users view their total income and expenses for a given month
* Add a separate check for database connectivity
* Avoid revealing whether an email is already registered
* Verify how client IP addresses are handled behind Render's proxy

## What I learned
I initially thought most of the work would be writing the endpoints. Quite a lot of it ended up being testing, debugging and getting everything working together.

For example, when I added login rate limiting I had to make sure attempts from one test didn't carry over into the next. I also learnt how to simulate time passing using pytest's monkeypatch so I could test a 60 second rate limit without having to wait a minute every time I ran the tests.

Getting the API running locally and then deploying it gave me a much better understanding of environment variables, containers and how an application connects to a separate database..

I've kept a [progress log](PROGRESS.md) throughout the project where I've written down what I built, what went wrong, what I learnt and what I planned to do next.
