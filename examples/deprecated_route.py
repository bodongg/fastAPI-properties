"""Mark an old route deprecated without removing it."""

from fastapi import FastAPI


app = FastAPI(title="Mark an old route deprecated without removing it")


@app.get('/listings', deprecated=True)
def old_listings():
    return [{'id': 1}]


@app.get('/properties')
def properties():
    return old_listings()


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert app.openapi()['paths']['/listings']['get']['deprecated'] is True
        assert client.get('/listings').json() == client.get('/properties').json()


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
