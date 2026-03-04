from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import app

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.mark.parametrize("new_status", ["available","pending"])
def test_patch_order_by_id(new_status):

    pet_id = 0

    # Create a new order
    order_data = {"pet_id": pet_id}
    post_response = api_helpers.post_api_data("/store/order", order_data)
    assert post_response.status_code == 201
    
    order = post_response.json()
    order_id = order["id"]

    # PATCH to update the order status
    patch_data = {"status": new_status}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)

    # Validate response code
    assert patch_response.status_code == 200
    patch_json = patch_response.json()

    assert patch_json["message"] == "Order and pet status updated successfully"

    # Step 6: Validate that the pet's status has been updated
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    pet_json = pet_response.json()
    assert pet_json["status"] == new_status
