"""Return an empty response after deletion."""

from fastapi import FastAPI
from fastapi import HTTPException, Response


app = FastAPI(title="Return an empty response after deletion")


saved = {1}


@app.delete('/saved/{listing_id}', status_code=204)
def remove(listing_id: int):
    if listing_id not in saved:
        raise HTTPException(404, 'Saved property missing')
    saved.remove(listing_id)
    return Response(status_code=204)


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        saved.add(1)
        response = client.delete('/saved/1')
        assert response.status_code == 204 and response.content == b''
        assert client.delete('/saved/1').status_code == 404


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
