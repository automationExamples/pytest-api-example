# Report

This report details the work completed for the project, including implemented features, bug fixes, and discovered issues.

## Implemented Features & Fixes

### `test_pet.py`
- **`test_pet_schema`**: This test was failing due to a schema validation error. The bug was in `schemas.py` where the `name` property of a pet was incorrectly defined as an `integer`. This has been corrected to `string`, and the test now passes.
- **`test_find_by_status_200`**: This test was extended to cover all pet statuses (`available`, `pending`, `sold`) through parameterization. It now validates the response code, the status of each pet in the response, and the schema of each pet object.
- **`test_get_by_id_404`**: This test was implemented to verify that the API correctly returns a 404 status code for non-existent pet IDs. It has been parameterized to check for various edge cases, including negative numbers and non-integer values.

### `test_store.py`
- **`test_patch_order_by_id`**: A new test was created for the `PATCH /store/order/{order_id}` endpoint.
  - A `pytest` fixture was implemented to create a unique pet and a corresponding order for each test run, ensuring test isolation and reliability.
  - The test validates that the API returns a 200 status code and the expected success message upon a successful PATCH request.
  - An additional assertion was added to confirm that the pet's status is correctly updated after the order is patched.
- **`schemas.py`**: An `order` schema was added to `schemas.py` to facilitate validation and improve the structure of the tests.

## Discovered Bugs
1. **Schema Bug**: In `schemas.py`, the `pet` schema had an incorrect type for the `name` property. It was set to `integer` but should have been `string`. This was fixed.
2. **Minor API Bug**: In `app.py`, the error message for an invalid status in the `PetFindByStatus.get` method was `f"Invalid pet status {status}"`, which would cause a `NameError`. The corrected f-string should be `f"Invalid pet status '{status}'"`. This was not fixed as it was out of scope of the primary tasks.
3. **Potential Logic Error**: In `app.py`, within the `OrderUpdateResource.patch` method, the line `order['status'] = update_data['status']` seems redundant, as the in-memory `orders` dictionary does not have a `status` field. The pet's status is updated correctly in the subsequent lines, so the API's observable behavior is correct. This was not fixed.
