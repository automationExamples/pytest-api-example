from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

# Fixture to create a new pet (to be ordered later)
@pytest.fixture
def create_pet():
    payload = {
        "id": 999,
        "name": "test-pet",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets/", payload)
    assert response.status_code in [200, 201, 409]  # allow 409 if pet already exists
    return payload

# Fixture to create a valid order
@pytest.fixture
def create_test_order(create_pet):
    payload = {
        "pet_id": create_pet["id"]
    }
    response = api_helpers.post_api_data("/store/order", payload)
    assert response.status_code == 201
    return response.json()

def test_patch_order_by_id(create_test_order):
    order = create_test_order
    order_id = order["id"]
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    assert response.status_code == 200
    assert response.json()["message"] == "Order and pet status updated successfully"
