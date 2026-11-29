"""Declare an error response schema in OpenAPI."""

from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel


app = FastAPI(title="Declare an error response schema in OpenAPI")


class ErrorResponse(BaseModel):
    detail: str


@app.get('/properties/{listing_id}', responses={404: {'model': ErrorResponse}})
def listing(listing_id: int):
    if listing_id != 1:
        raise HTTPException(404, 'Listing not found')
    return {'id': listing_id}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        operation = app.openapi()['paths']['/properties/{listing_id}']['get']
        assert 'application/json' in operation['responses']['404']['content']
        assert client.get('/properties/2').json() == {'detail': 'Listing not found'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
