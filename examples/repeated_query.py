"""Read repeated amenity query parameters."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Query


app = FastAPI(title="Read repeated amenity query parameters")


@app.get('/properties')
def listings(amenity: Annotated[list[str] | None, Query()] = None):
    return {'amenities': amenity or []}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties?amenity=gym&amenity=pool').json() == {'amenities': ['gym', 'pool']}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
