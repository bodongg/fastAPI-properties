"""Release a request resource after a response."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Depends


app = FastAPI(title="Release a request resource after a response")


closed = []


def open_catalog():
    try:
        yield {'name': 'Demo catalog'}
    finally:
        closed.append(True)


@app.get('/catalog')
def catalog(value: Annotated[dict, Depends(open_catalog)]):
    return value


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        before = len(closed)
        assert client.get('/catalog').json() == {'name': 'Demo catalog'}
        assert len(closed) == before + 1


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
