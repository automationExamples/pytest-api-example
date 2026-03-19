from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

def test_pet_schema():
    #store the endpoint path
    test_endpoint = "/pets/1" 
    #stores the respnse
    response = api_helpers.get_api_data(test_endpoint) 

    assert response.status_code == 200
    #comparing response against the schema
    validate(instance=response.json(), schema=schemas.pet) 

    #parameterize data for three statuses
@pytest.mark.parametrize("status", ["available", "pending", "sold"]) 
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus" 
    params = {
        "status": status 
    }

    #store the response body by callig the api
    response = api_helpers.get_api_data(test_endpoint, params) 

    assert_that(response.status_code, is_(200))

    response_body = response.json()

    #loop through the list of pets
    for pet in response_body: 
        #check the status and assert aginst the status
        assert_that(pet["status"], is_(status)) 
         #validate schema for each pet 
        validate(instance=pet, schema=schemas.pet)


@pytest.mark.parametrize("pet_id", [99999, -1, 0, "abc"])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert_that(response.status_code, is_(404))     #Response is returning 200 for the pet id=0, it should be 404. This is a bug.
