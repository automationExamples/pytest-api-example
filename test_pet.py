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
# Completed:
# - Investigated failing test and identified that the schema definition for "name"
#   in schemas.py was incorrectly defined as integer.
# - Updated the schema to use type "string" to match the API response.
# - Verified the endpoint returns HTTP 200 and the response matches the schema.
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
# Completed:
# - Extended parameterization to include all possible pet statuses.
# - Added validation for HTTP response code.
# - Verified each returned pet has the requested status.
# - Applied schema validation to each object in the response.
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params=params)

    assert response.status_code == 200

    response_json = response.json()
    assert isinstance(response_json, list)

    for pet in response_json:
        assert pet["status"] == status
        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
# Completed:
# - Parameterized the test with several invalid/non-existent pet IDs.
# - Verified the API returns HTTP 404 when a pet ID does not exist.
# - Edge cases include negative values and very large IDs.
@pytest.mark.parametrize("pet_id", [-1, 9999, 999999999])
def test_get_by_id_404(pet_id):
    """
    Validate that GET /pets/{pet_id} returns a 404 response
    for invalid or non-existent pet ids.
    """
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404