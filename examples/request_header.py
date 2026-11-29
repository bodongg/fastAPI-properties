"""Read a custom listing request header."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Header


app = FastAPI(title="Read a custom listing request header")


@app.get('/properties')
def listings(x_request_id: Annotated[str | None, Header()] = None):
    return {'request_id': x_request_id}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties', headers={'X-Request-ID': 'demo-1'}).json() == {'request_id': 'demo-1'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
