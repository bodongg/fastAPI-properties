"""Configure CORS for one frontend origin."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Configure CORS for one frontend origin")


app.add_middleware(
    CORSMiddleware,
    allow_origins=['https://listings.example.com'],
    allow_methods=['GET'],
)


@app.get('/properties')
def listings():
    return []


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        headers = {'Origin': 'https://listings.example.com', 'Access-Control-Request-Method': 'GET'}
        response = client.options('/properties', headers=headers)
        assert response.status_code == 200
        assert response.headers['access-control-allow-origin'] == headers['Origin']


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
