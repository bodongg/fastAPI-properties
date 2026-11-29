"""Filter internal fields with a response model."""

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Filter internal fields with a response model")


class PublicListing(BaseModel):
    id: int
    title: str


@app.get('/properties/1', response_model=PublicListing)
def listing():
    return {'id': 1, 'title': 'Loft', 'draft_note': 'Review photos'}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties/1').json() == {'id': 1, 'title': 'Loft'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
