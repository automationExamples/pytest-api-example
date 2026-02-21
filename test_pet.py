from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py

BUG FOUND: The 'name' property in schemas.py was incorrectly defined as type "integer"
instead of "string". Pet names (e.g., "snowball", "ranger") are strings, not integers.
Fix applied in schemas.py: changed "type": "integer" to "type": "string" for the name property.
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
@pytest.mark.parametrize("status", [("available"), ("sold"), ("pending")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)

    # Validate the appropriate response code
    assert_that(response.status_code, is_(200))

    # Response should be a list
    response_data = response.json()
    assert isinstance(response_data, list)

    # Validate each pet in the response
    for pet in response_data:
        # Validate the 'status' property is equal to the expected status
        assert_that(pet['status'], is_(status))

        # Validate the schema for each object in the response
        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases

BUG FOUND: Negative pet IDs (e.g., -1) are not matched by Flask's <int:pet_id> route,
resulting in a generic HTML 404 instead of the API's JSON 404 response. This means the
API does not handle negative ID edge cases gracefully via the pet endpoint.
'''
@pytest.mark.parametrize("pet_id", [
    999,     # Non-existent pet with a large ID
    100,     # Another non-existent ID
    50,      # Mid-range non-existent ID
])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    # Validate the 404 response code
    assert_that(response.status_code, is_(404))

    # Validate the response contains a meaningful error message
    response_data = response.json()
    assert_that(response_data['message'], contains_string(f"Pet with ID {pet_id} not found"))