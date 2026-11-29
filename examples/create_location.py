"""Return a Location header after creation."""

from fastapi import FastAPI
from fastapi import Response


app = FastAPI(title="Return a Location header after creation")


@app.get('/properties/{listing_id}', name='listing')
def listing(listing_id: int):
    return {'id': listing_id}


@app.post('/properties', status_code=201)
def create(response: Response):
    response.headers['Location'] = str(app.url_path_for('listing', listing_id=1))
    return {'id': 1}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.post('/properties')
        assert response.status_code == 201
        assert response.headers['location'] == '/properties/1'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
