"""Validate rental range boundaries together."""

from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator


app = FastAPI(title="Validate rental range boundaries together")


class RentRange(BaseModel):
    minimum: int = Field(ge=0)
    maximum: int = Field(ge=0)

    @model_validator(mode='after')
    def ordered(self):
        if self.maximum < self.minimum:
            raise ValueError('maximum must be at least minimum')
        return self


@app.post('/search')
def search(budget: RentRange):
    return budget


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.post('/search', json={'minimum': 100, 'maximum': 200}).status_code == 200
        assert client.post('/search', json={'minimum': 200, 'maximum': 100}).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
