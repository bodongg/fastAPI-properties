"""Initialize and clear inventory with lifespan."""

from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi import Request


@asynccontextmanager
async def lifespan(application):
    application.state.ids = [1, 7]
    try:
        yield
    finally:
        del application.state.ids


app = FastAPI(title="Initialize and clear inventory with lifespan", lifespan=lifespan)


@app.get('/properties')
def listings(request: Request):
    return {'ids': request.app.state.ids}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties').json() == {'ids': [1, 7]}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
