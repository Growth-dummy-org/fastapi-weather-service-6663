from fastapi import FastAPI

from . import store
from .models import Weather

# build variant 1
app = FastAPI(title="Weather service", version="0.1.1")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/weathers")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/weathers")
def create(item: Weather):
    store.add(item.name)
    return item
