# My Progress Log

## 2026/12/11

## Built
Setup WSL, VS code, Git and a Python venv. Made a FastAPI "hello" endpoint, a public GitHub rep, README, MIT license and .env.example.

## What went wrong
Ubuntu needed python3-venv installed. I had struggle with my Port 8000 , where the web browser was unable to find.

## Learned
A virtual environment keeps this projects packages separate. `@app.get("/")` links a URL and HTTP method to a Python function, and FastAPI turns the returned dictionary into JSON. "Address already in use" means another process is already listening on that port, here an old copy of my server.

## Next
M1, data models and authentication