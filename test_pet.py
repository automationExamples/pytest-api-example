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
    json_response = response.json()
    print(json_response)
    print(response.status_code)
    validate(instance=response.json(), schema=schemas.pet)

    '''
    got error while comparing response with schema. name is not a integer type. so i have updated the schema datatype as string in name type.
    '''


'''
pip install jsonschema to fix the import error
pip install PyHamcrest
'''

'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''


@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_find_by_status_200(status):
    global pet
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    # validate status code 200
    assert response.status_code == 200

    # response should be in list
    assert isinstance(response.json(), list)

    # validate the statuses
    for pet in response.json():
        assert pet["status"] == status, f"Expected status '{status}', got '{pet.get('status')}'"

    # validate the schema for each object

    validate(instance=pet, schema=schemas.pet)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''


@pytest.mark.parametrize("pet_id", [-1, 999999, "invalid"])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(test_endpoint)

    # validate 404 status code
    assert response.status_code == 404
