"""Map a public query name to a Python parameter."""

from fastapi import FastAPI
from typing import Annotated
from fastapi import Query


app = FastAPI(title="Map a public query name to a Python parameter")


@app.get('/properties')
def listings(max_price: Annotated[int, Query(alias='max-price', gt=0)]):
    return {'max_price': max_price}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties?max-price=1000').json() == {'max_price': 1000}
        assert client.get('/properties').status_code == 422


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
