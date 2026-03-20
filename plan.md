# plan.md

## Project
- repo: c:\Users\navde\pytest-api-example
- task: implement store order API + PATCH test + document status/bugs.

## README reference
- start server: `python app.py`
- run tests: `pytest -v --html=report.html`
- tasks: test_pet fixes, test_store patch test, note bugs.

## Changes made

### app.py
- enums: `ORDER_STATUS`
- models: `order_model`, `order_update_model`
- /store/order POST (order create)
- /store/order/<order_id> GET + PATCH
- in-memory:
  - `pets` list
  - `orders` dict

### test_store.py
- fixtures: `unique_order_id`, `order_payload`
- test `test_patch_order_by_id`
  - create order POST
  - update PATCH
  - assert 200 + success message
  - verify GET status updated
  - optional jsonschema validate if `schemas.order` exists

## Bug history/status

- old skip path: POST /store/order returned non-200/201 -> `pytest.skip`
- root cause: test petId points to unavailable pet (`1` = pending)
- fix: use available pet (0) or allow existing order behavior.
- added GET handler to avoid 405.
- remaining:
  - ensure order id type consistency between API and test (string/int)
  - verify upstream model is matching payload schema.

## validate
- start server: `python app.py`
- run test: `pytest -v --html=report.html`