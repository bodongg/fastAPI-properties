"""Validate a nested listing address."""

from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(title="Validate a nested listing address")


class Address(BaseModel):
    city: str = Field(min_length=1)
    postal_code: str = Field(pattern=r'^\d{4}$')


class Listing(BaseModel):
    title: str
    address: Address


@app.post('/properties')
def create(listing: Listing):
    return listing


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        payload = {'title': 'Loft', 'address': {'city': 'Pasig', 'postal_code': '1600'}}
        assert client.post('/properties', json=payload).json() == payload
        payload['address']['postal_code'] = 'bad'
        assert client.post('/properties', json=payload).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
