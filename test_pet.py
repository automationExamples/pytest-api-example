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
@pytest.mark.parametrize("status", [("available"), ("pending"), ("sold")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    
    # validate response code
    res_status_code = response.status_code
    assert_that(res_status_code, is_(200), f'Response Failed with code: {response.status_code}')

    # preset variables for validation
    test_pets = response.json()
    test_schema = schemas.pet

    for pet in test_pets:
        # validate pet status == expected status
        assert_that(pet["status"], contains_string(status), f'Unexpected status for pet: {pet}')

        # Validate schema
        try:
            validate(instance=pet, schema=test_schema)
        except Exception as e:
            assert_that(True, is_(False), f'Schema Validation error {e}')

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [999999, -1, "", "1", "foo", -1, False, [], {"example": "bar"}, None])
def test_get_by_id_404(pet_id):
    test_endpoint = None

    # check if pet_id is int, configure endpoint to none for consistent fail
    if isinstance(pet_id, int):
        test_endpoint = f'/pets/{pet_id}'
    else:
        test_endpoint = f'/pets/{None}'

    # get response and check for 404
    response = api_helpers.get_api_data(test_endpoint)
    res_status_code = response.status_code
    assert_that(res_status_code, is_(404), f'Expected 404 failed with code: {res_status_code} for id: {pet_id}')