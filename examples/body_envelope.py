"""Validate separate listing and contact body keys."""

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Validate separate listing and contact body keys")


class Listing(BaseModel):
    title: str


class Contact(BaseModel):
    display_name: str


@app.post('/properties')
def create(listing: Listing, contact: Contact):
    return {'title': listing.title, 'contact': contact.display_name}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        payload = {'listing': {'title': 'Loft'}, 'contact': {'display_name': 'Broker'}}
        assert client.post('/properties', json=payload).json() == {'title': 'Loft', 'contact': 'Broker'}
        assert client.post('/properties', json=payload['listing']).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
