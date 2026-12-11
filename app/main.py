# importing in FastAPI so I can make the app
from fastapi import FastAPI

# this is the main app object, everything will get attached to it
app = FastAPI()


# when someone sends a get request to "/" , the func below will run
@app.get("/")
def hello():
    # fastapi will turn this dictionary into json automatically
    return {"message": "hello"}