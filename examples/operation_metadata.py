"""Document a listing operation in OpenAPI."""

from fastapi import FastAPI


app = FastAPI(title="Document a listing operation in OpenAPI")


@app.get('/properties', summary='List properties', tags=['Inventory'], operation_id='listProperties')
def listings():
    return []


def check():
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        operation = client.get('/openapi.json').json()['paths']['/properties']['get']
        assert operation['summary'] == 'List properties'
        assert operation['tags'] == ['Inventory'] and operation['operationId'] == 'listProperties'


if __name__ == "__main__":
    check()
    print("HTTP checks passed.")
