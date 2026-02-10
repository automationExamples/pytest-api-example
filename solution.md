# Assignment Solution

## Test: test_pet.py

### test_find_by_status_200
**Requirements:**
1. Extending the parameterization to include all available statuses
2. Validate the appropriate response code
3. Validate the 'status' property in the response is equal to the expected status
4. Validate the schema for each object in the response

**Implementation:**
- Used `@pytest.mark.parametrize` to run the test for all three statuses: `available`, `sold`, and `pending`.
- Asserted `response.status_code == 200`.
- Iterated through the list of returned pets and verified that `pet['status']` affects the requested status parameter.
- Validated every pet object in the response list against the `schemas.pet` model using `jsonschema.validate`.

### test_get_by_id_404
**Requirements:**
1. Testing and validating the appropriate 404 response for /pets/{pet_id}
2. Parameterizing the test for any edge cases

**Implementation:**
- Parameterized the test with edge cases: `999` (non-existent ID), `-1` (negative ID), and `99999` (large ID).
- Asserted `response.status_code == 404`.
- Implement robust error validation that handles both JSON error messages and HTML 404 responses (which occur for invalid inputs like negative numbers), ensuring the test passes as long as the status code is correct.

## Test: test_store.py

### test_patch_order_by_id
**Requirements:**
1. Creating a function to test the PATCH request /store/order/{order_id}
2. *Optional* Consider using @pytest.fixture to create unique test data for each run
3. *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
4. Validate the response codes and values
5. Validate the response message "Order and pet status updated successfully"

**Implementation:**
- **Fixture:** Implemented `unique_order` fixture in `conftest.py`. This fixture creates a **new** pet with a unique ID (based on timestamp) and places an order for it before every test run. This ensures infinite test repeatability and isolation, preventing data exhaustion on the server.
- **Model:** Defined the `order` model in `schemas.py` and implemented validation within the test using `validate(instance=unique_order, schema=schemas.order)`.
- **Logic:**
  - Uses the fixture to get a valid order.
  - Sends a `PATCH` request to update status to 'sold'.
  - Validates status code `200`.
  - Validates the response body message matches "Order and pet status updated successfully".
  - Performs an additional verification step by fetching the pet (`GET /pets/{id}`) to confirm its status was actually updated to 'sold' in the database.

## Bug Fixes
- **`schemas.py`**: Fixed a critical bug where the `name` field in the `pet` schema was incorrectly defined as type `integer`. Changed it to `string` to match the API response.
