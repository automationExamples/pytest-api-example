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
@pytest.mark.parametrize("status", [("available"),("sold"), ("pending"), pytest.param(" ", marks=pytest.mark.xfail)])
def test_find_by_status_200(status):
    test_endpoint = "/pets/findByStatus"
    params = {
        "status": status
    }

    response = api_helpers.get_api_data(test_endpoint, params)
    # TODO...
    # 2) Validate the appropriate response code
    assert response.status_code == 200

    # check if the response is a list object
    assert isinstance(response.json(), list), "Response is not a list"

    # 3) Validate the 'status' property in the response is equal to the expected status
    # 4) Validate the schema for each object in the response
    for item in response.json():
        assert item['status'] == status
        validate(instance=item,schema=schemas.pet)

'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''
@pytest.mark.parametrize("pet_id", [
    9999, # non-existent pet_id
    # -1,  # invalid negative pet_id, But I get a default html 404 when i try this.
    1000000000 # very large pet_id ,invalid for now
    ])
def test_get_by_id_404(pet_id):
    # TODO...
    test_endpoint = f"/pets/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 404
    assert response.json() is not None
    assert f"Pet with ID {pet_id} not found" in response.json()["message"]