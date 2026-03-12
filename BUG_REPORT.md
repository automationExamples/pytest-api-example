# Bug Report

## `localhost:5000` can resolve to the wrong service

Endpoint or component  
`api_helpers.py` base URL / local environment routing

Expected behavior  
API test traffic should reach the local Flask application started for this repository.

Actual behavior  
Requests sent to `http://localhost:5000` returned `403 Forbidden` from Apple AirPlay instead of the Flask API.

Evidence  
`curl -i http://localhost:5000/pets/` returned `HTTP/1.1 403 Forbidden` with `Server: AirTunes/935.7.1`. The local Flask app was reachable on `http://127.0.0.1:5000`.

Notes on possible cause  
On this macOS environment, `localhost` traffic on port `5000` was intercepted by another listener, while the assessment API was bound on `127.0.0.1:5000`.

How the test implementation handled the issue  
The helper base URL was updated from `localhost` to `127.0.0.1` so the tests target the intended local API reliably.

## Pet schema defines `name` with the wrong type

Endpoint or component  
`schemas.pet`

Expected behavior  
The shared test schema should match the API contract and allow valid pet payloads returned by the application.

Actual behavior  
The starter schema defined `name` as an integer, while the API returns `name` as a string.

Evidence  
Local seed data in the API includes string values such as `"snowball"` and `"ranger"`. Schema validation would fail against valid API responses until the schema was corrected.

Notes on possible cause  
The schema appears to have been entered manually and drifted from the Flask-RESTX `pet_model`.

How the test implementation handled the issue  
The schema was corrected to require the fields actually returned by the API and to validate `name` as a string.

## Starter pet schema test relied on brittle hardcoded data

Endpoint or component  
`GET /pets/{id}` starter test in `test_pet.py`

Expected behavior  
A schema validation test should obtain a valid pet deterministically without assuming a specific seeded record is always the right choice in every environment.

Actual behavior  
The starter test requested `GET /pets/1` directly. That assumption is brittle if seed data changes or a different environment is used.

Evidence  
The assessment notes reported a failure against `/pets/1`. The included local app currently seeds pet ID `1`, but the test design still depends on fixed data rather than discovering a valid resource first.

Notes on possible cause  
The starter test was written against one known dataset instead of selecting a current valid pet dynamically.

How the test implementation handled the issue  
The test now retrieves `/pets/` first, selects a returned pet ID, and validates the resource fetched from `/pets/{id}`.

## Order state cannot be retrieved directly after PATCH

Endpoint or component  
`/store/order/{order_id}`

Expected behavior  
After updating an order, the API should ideally expose a way to retrieve the updated order so the changed order state can be verified directly.

Actual behavior  
The application implements `POST /store/order` and `PATCH /store/order/{order_id}`, but no `GET /store/order/{order_id}` route exists.

Evidence  
Reviewed local route definitions in `app.py`. Only POST and PATCH handlers are implemented for store orders.

Notes on possible cause  
The API surface is incomplete for full order lifecycle verification.

How the test implementation handled the issue  
The PATCH test verifies the success response message and confirms the related pet status changed via `GET /pets/{pet_id}`, which is the only externally observable state change available.

## Seeded pet availability is not stable across repeated test runs

Endpoint or component  
`POST /store/order` test data assumptions

Expected behavior  
Tests that need an orderable pet should remain deterministic even after prior test executions have mutated in-memory pet status.

Actual behavior  
Repeated runs can exhaust the initially seeded `available` pets because placing an order changes pet status from `available` to `pending`.

Evidence  
`GET /pets/findByStatus?status=available` returned an empty list during a later `pytest -v` run, causing the PATCH test setup to fail before the order request.

Notes on possible cause  
The local API stores data in memory and preserves that process state until the Flask server is restarted.

How the test implementation handled the issue  
The PATCH test now creates its own available pet before placing an order, keeping the flow deterministic and independent of prior API state.
