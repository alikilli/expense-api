![CI](https://github.com/alikilli/expense-api/actions/workflows/ci.yml/badge.svg)

## Expense API
This is a personal expense and income tracking REST API, that I am building only as a learning project using fake data.

## Status
In development. Whats working so far is registration and login (argon2 password hashing, JWT with 20min expiry), transaction CRUD where each user only sees their own data, 21 pytest tests, Docker compose with Postgres, and CI on github actions.

## Planned stack
Python, FastAPI, PostgreSQL, Docker, GitHub Actions.

## Run locally 
1.Copy `.env.example` to a new file called `.env`.

2.Fill in your own values.  `SECRET_KEY` can be any long random string, and `DB_PASSWORD` can be any password you make up. Dont use real ones, and never commit `.env`.

3.Start everything with:
    docker compose up --build

4.Open http://localhost:8000/docs to try the API.

To stop it press `Ctrl+C` and run `docker compose down`. All your 
data is kept between runs.

## Live Deployment
The API is deployed on Render using Docker and managed PostgreSQL.

. Live API: https://expense-api-service.onrender.com/docs
. HTTPS enabled
. Secrets configured through environmental variables
. Authentication, transaction CRUD, cross user read isolation and persistence after service restart which is verified against API

## Limitations for Deployment
. Free web service will go down after 15min of inactivity
. Free PostgreSQL database will expire after 30days
. A cold start might delay initial requests
