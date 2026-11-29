"""Filter properties by an optional city."""

from fastapi import FastAPI


app = FastAPI(title="Filter properties by an optional city")


LISTINGS = [{'id': 1, 'city': 'Pasig'}, {'id': 2, 'city': 'Makati'}]


@app.get('/properties')
def listings(city: str | None = None):
    return [row for row in LISTINGS if city is None or row['city'] == city]


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert len(client.get('/properties').json()) == 2
        assert client.get('/properties', params={'city': 'Pasig'}).json() == [LISTINGS[0]]


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
