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
@pytest.mark.parametrize("status", [("available"), ("sold"), ("pending")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    
    # Validate response code is 200
    assert response.status_code == 200
    
    # Get response data
    pets = response.json()
    
    # Validate each pet in the response
    for pet in pets:
        # Validate the status property matches expected status
        assert_that(pet['status'], is_(status))
        
        # Validate the schema for each pet object
        validate(instance=pet, schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [(999), (-1), (99999)])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"
    
    response = api_helpers.get_api_data(test_endpoint)
    
    # Validate response code is 404
    assert response.status_code == 404
    
    # Try to validate error message contains relevant information
    # Note: Some invalid routes (like negative IDs) may return HTML instead of JSON
    try:
        response_data = response.json()
        assert_that(response_data['message'], contains_string(str(pet_id)))
    except ValueError:
        # If we get HTML response instead of JSON, that's acceptable for 404
        # Just ensure we got the 404 status code which we already validated above
        pass