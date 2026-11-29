"""Validate integer property IDs."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Path


app = FastAPI(title="Validate integer property IDs")


@app.get('/properties/{listing_id}')
def listing(listing_id: Annotated[int, Path(gt=0)]):
    return {'id': listing_id}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties/8').json() == {'id': 8}
        assert client.get('/properties/0').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
