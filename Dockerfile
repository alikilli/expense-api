# start from a small python image
FROM python:3.14-slim

# dont make .pyc files, and show print/logs straight away
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# the app lives in /app inside the container
WORKDIR /app

# make a normal user so the app isnt running as root
RUN useradd --create-home appuser

# copy requirements first so docker can reuse the cached install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy my code in
COPY app ./app

# everything after this runs as appuser
USER appuser

# the port the app uses (just a note, doesnt open it)
EXPOSE 8000

# 0.0.0.0 so i can reach it from outside the container
CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]