from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_, has_entry

'''
TODO: Finish this test by...
1) Troubleshooting and fixing the test failure
The purpose of this test is to validate the response matches the expected schema defined in schemas.py
'''


def test_pet_schema():
    test_endpoint = "/pets/1"

    response = api_helpers.get_api_data(test_endpoint)

    assert_that(response.status_code, is_(200))
    assert_that(response.headers['Content-Type'],
                contains_string("application/json"))

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pets)


'''
TODO: Finish this test by...
1) Extending the parameterization to include all available statuses
2) Validate the appropriate response code
3) Validate the 'status' property in the response is equal to the expected status
4) Validate the schema for each object in the response
'''


@pytest.mark.parametrize('status', ['available', 'sold', 'pending'])
def test_find_by_status_200(status):
    test_endpoint = f'/pets/findByStatus?status={status}'
    params = {
        "status": status
    }

    params["status"] = status
    response = api_helpers.get_api_data(test_endpoint, params)

    assert_that(response.status_code, is_(200),
                f"Expected status code 200 but got {response.status_code}")

    for stat in response.json():
        assert_that(stat.get('status'), is_(status))
        validate(instance=stat, schema=schemas.pets)


'''
TODO: Finish this test by...
1) Testing and validating the appropriate 404 response for /pets/{pet_id}
2) Parameterizing the test for any edge cases
'''


@pytest.mark.parametrize('pet_id', [3, 999, -1])
def test_get_by_id_404(pet_id):
    test_endpoint = f"/pets/{pet_id}"
    params = {
        "pet_id": pet_id
    }
    params["pet_id"] = pet_id
    response = api_helpers.get_api_data(test_endpoint, params)

    assert_that(response.status_code, is_(404),
                f"Expected status code 404 but got {response.status_code}")
