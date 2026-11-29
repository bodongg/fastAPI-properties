"""Attach a service header in middleware."""

from fastapi import FastAPI
from fastapi import Request


app = FastAPI(title="Attach a service header in middleware")


@app.middleware('http')
async def add_service_header(request: Request, call_next):
    response = await call_next(request)
    response.headers['X-Service'] = 'property-demo'
    return response


@app.get('/status')
def status():
    return {'ok': True}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/status')
        assert response.status_code == 200 and response.headers['x-service'] == 'property-demo'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
