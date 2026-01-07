from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
#added imports for helper functions in a new helper file
import schema_helpers
from schema_helpers import safe_json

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
#updated parameters to include all status params - added pending, sold
@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    
    #validate appropriate response code
    assert response.status_code == 200

    response_json = response.json()

    #response should be a list
    assert isinstance(response_json, list)

    for pet in response_json:
        #validate the status property
        assert pet["status"] == status

        #validating schema for each object
        schema_helpers.validate_schema(
            instance=pet,
            schema=schemas.pet
        )


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
#parameterizing the edge cases
@pytest.mark.parametrize(
    "pet_id, expected_status",
    [
        (0, 200),            # API treats 0 as valid
        (-1, 404),           # invalid ID, no body
        (999999999, 404),    # non-existent
        ("invalid", 404),    # invalid type
    ]
)
def test_get_by_id_404(pet_id, expected_status):
    response = api_helpers.get_api_data(f"/pets/{pet_id}")

    #validate response code
    assert response.status_code == expected_status

    #safely validate error body if present
    if expected_status == 404:
        body = safe_json(response)

        #API may or may not return a body, valid either way
        if body is not None:
            assert "message" in body