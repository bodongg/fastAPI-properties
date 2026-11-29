"""Override a listing service in HTTP tests."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Depends


app = FastAPI(title="Override a listing service in HTTP tests")


def inventory():
    return [1, 2]


@app.get('/properties')
def listings(ids: Annotated[list[int], Depends(inventory)]):
    return {'ids': ids}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties').json() == {'ids': [1, 2]}
        app.dependency_overrides[inventory] = lambda: [99]
        try:
            assert client.get('/properties').json() == {'ids': [99]}
        finally:
            del app.dependency_overrides[inventory]


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
