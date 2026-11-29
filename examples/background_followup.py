"""Queue a lightweight follow-up after responding."""

from fastapi import FastAPI
from fastapi import BackgroundTasks


app = FastAPI(title="Queue a lightweight follow-up after responding")


recorded = []


def record_showing(listing_id: int):
    recorded.append(listing_id)


@app.post('/showings/{listing_id}', status_code=202)
def accept(listing_id: int, tasks: BackgroundTasks):
    tasks.add_task(record_showing, listing_id)
    return {'accepted': True}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        before = len(recorded)
        assert client.post('/showings/3').status_code == 202
        assert recorded[before:] == [3]


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
