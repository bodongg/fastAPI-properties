"""Return a structured not-found error."""

from fastapi import FastAPI
from fastapi import HTTPException


app = FastAPI(title="Return a structured not-found error")


@app.get('/properties/{listing_id}')
def listing(listing_id: int):
    if listing_id != 1:
        raise HTTPException(404, detail={'code': 'listing_missing'})
    return {'id': listing_id}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/properties/2')
        assert response.status_code == 404
        assert response.json() == {'detail': {'code': 'listing_missing'}}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
