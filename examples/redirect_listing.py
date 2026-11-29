"""Redirect a retired listing URL."""

from fastapi import FastAPI
from fastapi.responses import RedirectResponse


app = FastAPI(title="Redirect a retired listing URL")


@app.get('/old/1', response_class=RedirectResponse)
def old_listing():
    return RedirectResponse('/properties/1', status_code=308)


@app.get('/properties/1')
def listing():
    return {'id': 1}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/old/1', follow_redirects=False)
        assert response.status_code == 308 and response.headers['location'] == '/properties/1'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
