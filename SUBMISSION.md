# QA Automation Task Submission

## Setup Completed
- Cloned repository and installed dependencies.
- Ran local API server and executed pytest suite.

## Changes Implemented
1. Updated schema in `schemas.py`
- Fixed `pet.name` type from `integer` to `string`.

2. Completed TODOs in `test_pet.py`
- Kept schema validation test and verified response against schema.
- Extended status parameterization to `available`, `pending`, `sold`.
- Added response code and status assertions.
- Added schema validation for each returned pet object.
- Implemented parameterized 404 test for invalid pet IDs.

3. Completed TODO in `test_store.py`
- Implemented PATCH order flow test:
  - Find available pet (or create one if none available)
  - Create order
  - PATCH order status
  - Validate response code and success message
  - Validate pet status update

## Test Execution
- Command used: `pytest -v --html=report.html`
- Result: `8 passed`

## Bugs Found
1. `schemas.py`: `pet.name` was incorrectly typed as `integer`.
2. `app.py`: invalid-status error message in `findByStatus` uses literal `{status}` text.
3. `app.py`: in-memory global state (`pets`, `orders`) can cause test-state coupling between runs.
