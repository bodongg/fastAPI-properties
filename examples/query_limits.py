"""Bound listing pagination inputs."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Query


app = FastAPI(title="Bound listing pagination inputs")


LISTINGS = [{'id': value} for value in range(1, 5)]


@app.get('/properties')
def listings(offset: Annotated[int, Query(ge=0)] = 0,
             limit: Annotated[int, Query(ge=1, le=50)] = 10):
    return LISTINGS[offset:offset + limit]


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties?offset=1&limit=2').json() == [{'id': 2}, {'id': 3}]
        assert client.get('/properties?limit=51').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
