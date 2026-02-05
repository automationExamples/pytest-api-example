from jsonschema import validate, ValidationError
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
       
    try:
        # Validate the response schema against the defined schema in schemas.py
        validate(instance=response.json(), schema=schemas.pet)
    except ValidationError as e:
        pytest.fail(f"Response schema validation failed: {e.message}")


'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", ["available", "sold", "pending"])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    # Check the request was successful
    assert response.status_code == 200, f"Unexpected status code: {response.status_code}"

    data = response.json()
    for obj in data:
        #validate the status matches with expected status
        assert obj['status'] == status, f"Expected status '{status}', got '{obj['status']}'"
        try:
            # Validate the each object in response matches the defined schema in schemas.py
            validate(instance=obj['id'], schema=schemas.pet['properties']['id'])
            validate(instance=obj['name'], schema=schemas.pet['properties']['name'])
            validate(instance=obj['type'], schema=schemas.pet['properties']['type'])
            validate(instance=obj['status'], schema=schemas.pet['properties']['status'])
        except Exception as e:
            pytest.fail(f"Individual object schema validation failed: {e.message}")
    


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("id", [6,10,-1,None,"X"])
def test_get_by_id_404(id):
    # TODO...    
    #test_endpoint = "/pets/{id}".format(id=id)
    test_endpoint = f"/pets/{id}"

    response = api_helpers.get_api_data(test_endpoint, None)
    assert response.status_code == 404, f"Unexpected status code: {response.status_code}"