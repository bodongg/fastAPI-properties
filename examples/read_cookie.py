"""Read a saved property view preference."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Cookie


app = FastAPI(title="Read a saved property view preference")


@app.get('/preferences')
def preferences(listing_view: Annotated[str, Cookie()] = 'grid'):
    return {'view': listing_view}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/preferences').json() == {'view': 'grid'}
        client.cookies.set('listing_view', 'list')
        assert client.get('/preferences').json() == {'view': 'list'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
