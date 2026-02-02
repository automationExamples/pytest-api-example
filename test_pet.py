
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
    """ purpose :
    - calling Get /pets/1
    - Ensuring we get HTTP 200 response
    - Validating the response schema against the defined schema in schemas.py"""
    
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

@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    """
    Purpose:
    - Call GET /pets/findByStatus?status=<status>
    - For valid statuses: expect 200
    - Response should be a list
    - Every pet in the list should have pet['status'] == status
    - Every pet object should match schemas.pet
    """

    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    # 1) Validate response code
    assert response.status_code == 200
    data = response.json()

    # 2) Should return a list 
    assert isinstance(data, list)

    # 3) Validate each item 
    for pet in data: 
        # status should match waht we ask for 
        assert_that(pet.get("status"), is_(status))

        # schema validation for each pet object

        validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''

@pytest.mark.parametrize("pet_id", [-1])
def test_get_by_id_404_invalid_route_returns_404(pet_id):
    """Purpose:
    - Call GET /pets/<pet_id> with an invalid route param (negative)
    - Expect 404
    Why:
    - Flask route may not match negative ints, so response can be HTML not JSON.
    """
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
    # Do NOT call response.json() because Flask may return HTML for this case.


@pytest.mark.parametrize("pet_id", [9999, 999999])
def test_get_by_id_404_valid_route_returns_json_message(pet_id):
    """Purpose:
    - Call GET /pets/<pet_id> with a non-existing pet_id that still matches the route
    - Expect 404 and JSON message
    """
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404

    body = response.json()
    assert "message" in body


