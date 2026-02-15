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
# Task 1: The test itself was correct - the bug was in schemas.py where "name" type was "integer" instead of "string"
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
# Task 2: Extended parameterization to include all statuses, added assertions and schema validation
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 200

    for pet in response.json():
        assert pet["status"] == status
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
# Task 3: Implemented 404 test with parameterized edge cases
@pytest.mark.parametrize("pet_id", [9999, -1])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404

# Additional bug: Verifies the f-string fix - error message should contain the actual invalid status, not literal "{status}"
def test_find_by_invalid_status_400():
    test_endpoint = "/pets/findByStatus"
    invalid_status = "invalid"
    params = {"status": invalid_status}

    response = api_helpers.get_api_data(test_endpoint, params)

    assert response.status_code == 400
    assert_that(response.json()["message"], contains_string(invalid_status))