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
    # Fetch a single pet to validate response structure
    response = api_helpers.get_api_data("/pets/1")
    assert response.status_code == 200

    # Ensure the response matches our pet schema
    pet_data = response.json()
    validate(instance=pet_data, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    # Request pets filtered by status
    response = api_helpers.get_api_data("/pets/findByStatus", {"status": status})
    assert response.status_code == 200

    # Verify all returned pets match the requested status and schema
    results = response.json()
    for pet in results:
        assert pet["status"] == status, f"Expected {status}, got {pet['status']}"
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [999, 9999, -1])
def test_get_by_id_404(pet_id):
    # Try to fetch non-existent pets with various invalid IDs
    response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert response.status_code == 404
    
    # Verify error message is descriptive
    error_msg = response.json()["message"]
    assert_that(error_msg, contains_string("not found"))