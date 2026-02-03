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
@pytest.mark.parametrize("status", [("available")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    # Validate response code
    assert_that(response.status_code, is_(200))
    response_json = response.json()

    # Ensure reponse is a list
    assert_that(isinstance(response_json, list), is_(True))

    # Validate each pet in the response
    for pet in response_json:
        # Validate the 'status' property
        assert_that(pet.get("status"), is_(status))
        # Validate the schema
        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''

@pytest.mark.parametrize("pet_id", [-1, 999999, "invalid"])
def test_get_by_id_404(pet_id):
    # TODO...
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    # Validate response code
    assert_that(response.status_code, is_(404))
    content_type = response.headers.get("Content-Type", "")

    if "application/json" in content_type:
        response_json = response.json()
        if "message" in response_json:
            assert_that(response_json["message"].lower(), contains_string("not found"))
    