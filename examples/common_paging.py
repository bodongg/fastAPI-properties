"""Reuse pagination through dependency injection."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Depends, Query


app = FastAPI(title="Reuse pagination through dependency injection")


def paging(limit: Annotated[int, Query(ge=1, le=40)] = 10):
    return {'limit': limit}


@app.get('/properties')
def listings(page: Annotated[dict, Depends(paging)]):
    return page


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties?limit=8').json() == {'limit': 8}
        assert client.get('/properties?limit=0').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
