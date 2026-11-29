"""Mount a separate inventory application."""

from fastapi import FastAPI


app = FastAPI(title="Mount a separate inventory application")


inventory = FastAPI(title='Inventory')


@inventory.get('/status')
def status():
    return {'ready': True}


app.mount('/inventory', inventory)


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert client.get('/inventory/status').json() == {'ready': True}
        assert client.get('/inventory/openapi.json').json()['info']['title'] == 'Inventory'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
