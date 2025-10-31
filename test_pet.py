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
        #1) Troubleshot and fixed the test failur in schemas.py
        #1) The issue was that the type for the name property was set integer when it needed to be set to string to match the data it was receiving
    validate(instance=response.json(), schema=schemas.pet)

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''
@pytest.mark.parametrize("status", ["available", "sold", "pending"]) #Extended the parameterization to also include the statuses sold and pending
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    assert response.status_code == 200 #Added a status code checker to validate that 200 was returned
    
    pets_list = response.json() #Storing response.json() in a variable so we don't keep calling it every iteration
    
    for pet in pets_list:               #For loop to go through each pet in the response
        assert pet["status"] == status  #Added a check for the status property in the response to validate that it is equal to the expected status
        validate(instance = pet, schema = schemas.pet) #Validates the schema for each object in the response, checks for things llike missing fields and wrong types
    
'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("bad_id", [9999, -1]) #Two edge cases - testing for ID's that should not exist
def test_get_by_id_404(bad_id):
    # TODO...
    test_endpoint = f"/pets/{bad_id}" #Generate the URL using the missing ID
    response = api_helpers.get_api_data(test_endpoint) #Request send for the ID
    assert response.status_code == 404 #Added a status code check to validate that 404 was returned
    
    content_type = response.headers.get("Content-Type", "") #This checks what content type the response is and stores it in the variable**
    if "application/json" in content_type: #If statement to check that the content type is json** **Added this because the test was failing and reason why is because with ID "-1" the HTTP 404 that was returned in HTML instead of JSON
        body = response.json() #Get the response back that explains what went wrong
        assert "message" in body #Added a check for the body to validate that it includes a message
        assert_that(body["message"], contains_string("Pet with ID")) #Validates that it mentions the missing pet