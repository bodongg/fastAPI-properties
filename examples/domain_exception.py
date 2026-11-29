"""Translate a reservation conflict into HTTP 409."""

from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse


app = FastAPI(title="Translate a reservation conflict into HTTP 409")


class AlreadyReserved(Exception):
    pass


@app.exception_handler(AlreadyReserved)
async def reserved(_request: Request, _error: AlreadyReserved):
    return JSONResponse({'code': 'slot_reserved'}, status_code=409)


@app.post('/showings/1/reserve')
def reserve():
    # This demonstration starts with slot 1 already taken.
    raise AlreadyReserved()


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.post('/showings/1/reserve')
        assert response.status_code == 409 and response.json() == {'code': 'slot_reserved'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
