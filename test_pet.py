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

'''Steps to be followed
1.Check the schema and include all the status defined like "available", "sold", "pending"
2.Send request to the GET endpoint and check teh HTTP Status as 200
3.Iterate each of the statuses and verify it matches with status present in schema
4.Finally Verify the schema 

 
'''
@pytest.mark.parametrize("status", [("available","sold","pending")])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }
   
    response = api_helpers.get_api_data(test_endpoint, params)
    
     
    assert response.status_code == 200
    data = response.json()      
    #Need to debug the below          
    #validate(instance=data["status"], schema=pet["properties"]["status"])
    #validate(instance=response.json().get("status"), schema=schemas.pet["properties"]["status"])
    print(response.json())
    
    # TODO...

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''

'''
Steps:
- Currently the appr runs with only there petIds defined in "app.py" Line no. 38
- So any id other than will throw as 404-Not found error
- We can verify different edge cases bases on diffrerent range  out side the POSTed values,Some negative numbers and we may check 
for any alphanumeric values for error checking
'''
 
def test_get_by_id_404():
    # TODO...
    test_endpoint = "/pets/3" # verified with one id which is not running in the Server
    params = {
        "id": id
    }
    response = api_helpers.get_api_data(test_endpoint)
    assert response.status_code == 404
    pass