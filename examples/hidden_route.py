"""Exclude a diagnostic route from the schema."""

from fastapi import FastAPI


app = FastAPI(title="Exclude a diagnostic route from the schema")


@app.get('/diagnostics', include_in_schema=False)
def diagnostics():
    return {'ready': True}


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        assert '/diagnostics' not in app.openapi()['paths']
        assert client.get('/diagnostics').json() == {'ready': True}


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
