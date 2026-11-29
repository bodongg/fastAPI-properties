"""Collect filters in a query model."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Query
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI(title="Collect filters in a query model")


class Filters(BaseModel):
    model_config = ConfigDict(extra='forbid')
    city: str | None = None
    min_bedrooms: int = Field(default=0, ge=0)


@app.get('/properties')
def listings(filters: Annotated[Filters, Query()]):
    return filters


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties?min_bedrooms=2').json()['min_bedrooms'] == 2
        assert client.get('/properties?typo=2').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
