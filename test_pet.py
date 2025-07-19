from jsonschema import ValidationError, validate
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

    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    # Validate the response schema against the defined schema in schemas.py
    try:
        validate(instance=response.json(), schema=schemas.pet)
    except ValidationError as e:
        pytest.fail(f"Response does not match schema: {e.message}")

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''

@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    for pet in response.json():
        assert pet["status"] == status, f"Expected status {status}, got {pet['status']}"
        try:
            validate(instance=pet, schema=schemas.pet)
        except ValidationError as e:
            pytest.fail(f"Response does not match schema: {e.message}")

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
def test_get_by_id_404():
    test_endpoint = "/pets/99999"  # Non-existent pet ID
    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"