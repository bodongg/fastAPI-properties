"""Serve a plain-text service status."""

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse


app = FastAPI(title="Serve a plain-text service status")


@app.get('/ready', response_class=PlainTextResponse)
def ready():
    return 'ready'


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/ready')
        assert response.text == 'ready' and response.headers['content-type'].startswith('text/plain')


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
