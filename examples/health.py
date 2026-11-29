"""Expose a health endpoint."""

from fastapi import FastAPI


app = FastAPI(title="Expose a health endpoint")


@app.get('/health')
def health():
    return {'status': 'ok'}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/health').json() == {'status': 'ok'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
