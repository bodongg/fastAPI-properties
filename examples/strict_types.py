"""Reject strings for strict bedroom counts."""

from fastapi import FastAPI
from pydantic import BaseModel, Field, StrictInt


app = FastAPI(title="Reject strings for strict bedroom counts")


class Listing(BaseModel):
    bedrooms: StrictInt = Field(ge=0)


@app.post('/properties')
def create(listing: Listing):
    return listing


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.post('/properties', json={'bedrooms': 2}).json() == {'bedrooms': 2}
        assert client.post('/properties', json={'bedrooms': '2'}).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
