"""Register a fixed route before an ID route."""

from fastapi import FastAPI


app = FastAPI(title="Register a fixed route before an ID route")


@app.get('/properties/featured')
def featured():
    return {'ids': [4, 8]}


@app.get('/properties/{listing_id}')
def listing(listing_id: int):
    return {'id': listing_id}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties/featured').json() == {'ids': [4, 8]}
        assert client.get('/properties/4').json() == {'id': 4}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
