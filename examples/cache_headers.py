"""Set a short cache lifetime for public listing metadata."""

from fastapi import FastAPI
from fastapi import Response


app = FastAPI(title="Set a short cache lifetime for public listing metadata")


@app.get('/property-types')
def property_types(response: Response):
    response.headers['Cache-Control'] = 'public, max-age=60'
    return ['condo', 'house']


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/property-types')
        assert response.json() == ['condo', 'house']
        assert response.headers['cache-control'] == 'public, max-age=60'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
