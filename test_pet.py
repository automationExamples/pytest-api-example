from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py

Enhancements added:
- Added defensive checks for JSON parsing
- Added explicit assertion messages for clarity

'''
def test_pet_schema(api_client):
    # test_endpoint = "/pets/1"

    """
    Validates that /pets/{id} returns a response matching the pet schema.
    """
    response = api_client.get("/pets/1")


    assert response.status_code == 200, "Expected 200 for valid pet ID"

    body = response.json()
    assert isinstance(body, dict), "Expected JSON object for pet response"

    validate(instance=body, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response

Enhancements added:
- Full status coverage: available, pending, sold
- Schema validation for each returned object
- Defensive checks for list responses

'''
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(api_client, status):
    """
    Validates:
    - 200 response
    - Returned items match requested status
    - Each item matches the pet schema
    """
    response = api_client.get("/pets/findByStatus", params={"status": status})

    assert response.status_code == 200, f"Expected 200 for status={status}"

    items = response.json()
    assert isinstance(items, list), "Expected list of pets"

    for item in items:
        assert item.get("status") == status, (
            f"Expected status '{status}' but got '{item.get('status')}'"
        )
        validate(instance=item, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''

@pytest.mark.parametrize("pet_id, expected_code, expected_fragment", [
    ("abc", 404, "Not Found"),
    ("!@#$%", 404, "Not Found"),
    (" " * 50, 404, "Not Found"),
    ("true", 404, "Not Found"),
    ("false", 404, "Not Found"),
    ("null", 404, "Not Found"),
    ("[]", 404, "Not Found"),
    ("{}", 404, "Not Found"),
    ("a" * 300, 404, "Not Found"),
])
def test_get_by_id_404(api_client, pet_id, expected_code, expected_fragment):
    """
    Negative tests for /pets/{pet_id} using non-numeric and edge-case inputs.
    """
    response = api_client.get(f"/pets/{pet_id}")

    assert response.status_code == expected_code, (
        f"Expected {expected_code} for pet_id={pet_id}"
    )

    # Prefer JSON error message when provided
    try:
        body = response.json()
        if isinstance(body, dict):
            message = body.get("message", "")
            assert expected_fragment in message
        else:
            assert_that(str(body), contains_string(expected_fragment))
    except ValueError:
        # Fallback to raw text
        assert_that(response.text, contains_string(expected_fragment))

    # Prefer JSON error message when provided, otherwise check response text
    try:
        body = response.json()
        if isinstance(body, dict):
            message = body.get("message", "")
            assert expected_fragment in message
        else:
            assert_that(str(body), contains_string(expected_fragment))
    except ValueError:
         # Response is not JSON
        assert_that(response.text, contains_string(expected_fragment))
