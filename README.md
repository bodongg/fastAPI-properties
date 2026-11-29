# FastAPI property cookbook

These independent examples use fictional property listings to demonstrate routing, validation, dependency injection, HTTP responses, and OpenAPI. Each file includes a direct HTTP check.

## Run an example

Use Python 3.14. From the repository root, create and activate a virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python examples/health.py
python -m uvicorn examples.health:app --reload
```

Open http://127.0.0.1:8000/docs for interactive documentation. Change the module name to serve a different example.

## Examples

### Routing

- [Expose a health endpoint](examples/health.py)
- [Validate integer property IDs](examples/path_ids.py)
- [Register a fixed route before an ID route](examples/static_priority.py)
- [Restrict a neighborhood path to named choices](examples/neighborhood_enum.py)
- [Group listing routes with an API router](examples/router_prefix.py)
- [Mount a separate inventory application](examples/mounted_app.py)

### Requests

- [Filter properties by an optional city](examples/optional_query.py)
- [Bound listing pagination inputs](examples/query_limits.py)
- [Map a public query name to a Python parameter](examples/query_alias.py)
- [Read repeated amenity query parameters](examples/repeated_query.py)
- [Collect filters in a query model](examples/query_model.py)
- [Read a custom listing request header](examples/request_header.py)
- [Read a saved property view preference](examples/read_cookie.py)

### Models

- [Validate a listing creation body](examples/create_model.py)
- [Validate a nested listing address](examples/nested_address.py)
- [Validate rental range boundaries together](examples/model_validator.py)
- [Distinguish omitted fields from explicit null](examples/partial_update.py)
- [Validate separate listing and contact body keys](examples/body_envelope.py)
- [Parse and serialize ISO listing dates](examples/listing_dates.py)
- [Reject strings for strict bedroom counts](examples/strict_types.py)

### Responses

- [Filter internal fields with a response model](examples/public_response.py)
- [Return a Location header after creation](examples/create_location.py)
- [Return an empty response after deletion](examples/empty_delete.py)
- [Redirect a retired listing URL](examples/redirect_listing.py)
- [Stream a small listing export](examples/stream_csv.py)
- [Serve a plain-text service status](examples/plain_text.py)
- [Write a listing preference cookie](examples/set_cookie.py)
- [Set a short cache lifetime for public listing metadata](examples/cache_headers.py)

### Errors

- [Return a structured not-found error](examples/missing_listing.py)
- [Translate a reservation conflict into HTTP 409](examples/domain_exception.py)

### Dependencies

- [Reuse pagination through dependency injection](examples/common_paging.py)
- [Override a listing service in HTTP tests](examples/override_service.py)
- [Release a request resource after a response](examples/resource_cleanup.py)

### Application

- [Initialize and clear inventory with lifespan](examples/lifespan_cache.py)
- [Attach a service header in middleware](examples/response_middleware.py)
- [Configure CORS for one frontend origin](examples/cors_preflight.py)
- [Queue a lightweight follow-up after responding](examples/background_followup.py)
- [Send a listing update over a WebSocket](examples/websocket_updates.py)

### OpenAPI

- [Document a listing operation in OpenAPI](examples/operation_metadata.py)
- [Declare an error response schema in OpenAPI](examples/documented_errors.py)
- [Mark an old route deprecated without removing it](examples/deprecated_route.py)
- [Exclude a diagnostic route from the schema](examples/hidden_route.py)

[FastAPI user guide](https://fastapi.tiangolo.com/tutorial/)
