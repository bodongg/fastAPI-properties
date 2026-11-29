"""Distinguish omitted fields from explicit null."""

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Distinguish omitted fields from explicit null")


class ListingPatch(BaseModel):
    description: str | None = None
    published: bool = False


@app.patch('/properties/1')
def update(patch: ListingPatch):
    listing = {'description': 'Sunny studio', 'published': True}
    return listing | patch.model_dump(exclude_unset=True)


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.patch('/properties/1', json={}).json()['description'] == 'Sunny studio'
        assert client.patch('/properties/1', json={'description': None}).json() == {'description': None, 'published': True}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
