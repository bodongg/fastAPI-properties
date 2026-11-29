"""Write a listing preference cookie."""

from fastapi import FastAPI
from typing import Literal
from fastapi import Response


app = FastAPI(title="Write a listing preference cookie")


@app.put('/preferences/{layout}')
def preferences(layout: Literal['grid', 'list'], response: Response):
    response.set_cookie('listing_view', layout, httponly=True, samesite='lax')
    return {'layout': layout}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.put('/preferences/list')
        assert response.cookies['listing_view'] == 'list'
        assert 'HttpOnly' in response.headers['set-cookie']


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
