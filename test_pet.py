from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''
def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", [
    "available",
    "pending",
    "sold",
])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate HTTP status
    assert response.status_code == 200

    data = response.json()

    # Normalize to a list so we can validate each object
    if isinstance(data, dict):
        # If API wraps results in an object, try to find the list
        items = data.get('pets') or data.get('items') or [data]
    else:
        items = data

    assert isinstance(items, list), "Expected a list of pet objects"

    # Validate each returned object
    for item in items:
        # status property should match the requested status
        assert item.get('status') == status
        # Validate schema for each object
        validate(instance=item, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [0, -1, 999999, "not-found"])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/76565"

    response = api_helpers.get_api_data(test_endpoint)

    # Expecting 404 for non-existent or invalid IDs
    assert response.status_code == 404