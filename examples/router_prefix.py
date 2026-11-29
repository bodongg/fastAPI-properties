"""Group listing routes with an API router."""

from fastapi import FastAPI
from fastapi import APIRouter


app = FastAPI(title="Group listing routes with an API router")


router = APIRouter(prefix='/properties', tags=['Properties'])


@router.get('/count')
def count():
    return {'count': 2}


app.include_router(router)


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/properties/count').json() == {'count': 2}
        assert app.openapi()['paths']['/properties/count']['get']['tags'] == ['Properties']


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
