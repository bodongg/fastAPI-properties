"""Restrict a neighborhood path to named choices."""

from fastapi import FastAPI
from enum import Enum


app = FastAPI(title="Restrict a neighborhood path to named choices")


class Area(str, Enum):
    north = 'north'
    riverside = 'riverside'


@app.get('/areas/{area}')
def area_name(area: Area):
    return {'area': area.value}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/areas/riverside').json() == {'area': 'riverside'}
        assert client.get('/areas/unknown').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
