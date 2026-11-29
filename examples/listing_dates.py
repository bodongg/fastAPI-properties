"""Parse and serialize ISO listing dates."""

from fastapi import FastAPI
from datetime import date
from pydantic import BaseModel


app = FastAPI(title="Parse and serialize ISO listing dates")


class Availability(BaseModel):
    available_from: date


@app.post('/availability')
def availability(value: Availability):
    return value


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.post('/availability', json={'available_from': '2026-12-01'}).json() == {'available_from': '2026-12-01'}
        assert client.post('/availability', json={'available_from': 'not-a-date'}).status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
