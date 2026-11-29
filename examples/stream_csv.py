"""Stream a small listing export."""

from fastapi import FastAPI
from fastapi.responses import StreamingResponse


app = FastAPI(title="Stream a small listing export")


def rows():
    yield 'id,city\n'
    yield '1,Pasig\n'
    yield '2,Makati\n'


@app.get('/exports/properties')
def export():
    return StreamingResponse(rows(), media_type='text/csv')


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        response = client.get('/exports/properties')
        assert response.headers['content-type'].startswith('text/csv')
        assert response.text.splitlines() == ['id,city', '1,Pasig', '2,Makati']


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
