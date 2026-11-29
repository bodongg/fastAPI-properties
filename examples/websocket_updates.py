"""Send a listing update over a WebSocket."""

from fastapi import FastAPI
from fastapi import WebSocket


app = FastAPI(title="Send a listing update over a WebSocket")


@app.websocket('/updates')
async def updates(socket: WebSocket):
    await socket.accept()
    await socket.send_json({'listing_id': 4, 'status': 'available'})
    await socket.close()


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        with client.websocket_connect('/updates') as socket:
            assert socket.receive_json() == {'listing_id': 4, 'status': 'available'}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
