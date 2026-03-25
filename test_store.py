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

@pytest.mark.parametrize("pet_id", [0, 2]) # only available pets
def test_patch_order_by_id(pet_id):
    # Step 1: Create an order first (required for PATCH)
    order_payload = {
        "pet_id": pet_id  # must be an 'available' pet
    }

    order_response = api_helpers.post_api_data("/store/order", order_payload)
    assert order_response.status_code == 201

    order_data = order_response.json()
    order_id = order_data["id"]

    # Step 2: PATCH the order
    patch_payload = {
        "status": "sold"
    }

    patch_endpoint = f"/store/order/{order_id}"
    patch_response = api_helpers.patch_api_data(patch_endpoint, patch_payload)

    # Step 3: Validate response
    assert patch_response.status_code == 200

    data = patch_response.json()

    # Validate message (ONLY thing returned)
    assert "message" in data
    assert "updated successfully" in data["message"]
