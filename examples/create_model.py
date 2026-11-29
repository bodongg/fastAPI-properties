"""Validate a listing creation body."""

from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(title="Validate a listing creation body")


class ListingInput(BaseModel):
    title: str = Field(min_length=1, max_length=80)
    monthly_rent: int = Field(gt=0)


@app.post('/properties', status_code=201)
def create(listing: ListingInput):
    return listing


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.post('/properties', json={'title': 'Loft', 'monthly_rent': 1000})
        assert response.status_code == 201 and response.json()['title'] == 'Loft'
        assert client.post('/properties', json={'title': 'Loft', 'monthly_rent': 0}).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
