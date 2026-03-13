from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    # Adding a dynamic Response logging if test fails
    assert response.status_code == 200, f"Unexpected status: {response.status_code}"

    data = response.json()

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=data,schema=schemas.pet)

    # Bug observed : Schema expected name as integer but API returned string → update schema to "type": "string".

@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):

    test_endpoint = "/pets/findByStatus"

    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate response code
    assert response.status_code == 200, f"Unexpected status: {response.status_code}"

    data = response.json()

    # Validate the response is list
    assert isinstance(data, list), "Response is not a list"

    for pet in data:

        # Validate the status property
        assert pet["status"] == status, f"Pet status mismatch. Expected {status} but got {pet['status']}"

        # Validate the schema for each schema object
        validate(instance=pet, schema=schemas.pet)

        # Bug observed : Schema expected name as integer but API returned string → update schema to "type": "string".


@pytest.mark.parametrize("pet_id", [
    8967554456,    # very large non-existing id
    -1,            # negative id
    "test",        # string id
    2.9,           # float id
    "@$#",         # special chars
])

def test_get_by_id_404(pet_id):

    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    # Validate the response code
    assert response.status_code == 404, f"Expected 404 but got {response.status_code}"

    # Additional edge case validation of response body. ex: looking for a particular message
    try:
        data = response.json()  # may fail if server returns HTML
        # If JSON, optionally check message
        assert "message" in data
    except ValueError:
        # Not JSON (HTML), just log
        print(f"Response body is not JSON: {response.text[:200]}")