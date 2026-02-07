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
def test_patch_order_by_id():
    # Create an order for an available pet (pet id 0 is available in app.py)
    order_payload = {"pet_id": 0}
    post_resp = api_helpers.post_api_data("/store/order", order_payload)
    assert post_resp.status_code == 201

    order = post_resp.json()
    assert 'id' in order
    order_id = order['id']

    # After creating the order, the pet should be set to 'pending'
    pet_resp = api_helpers.get_api_data("/pets/0")
    assert pet_resp.status_code == 200
    assert pet_resp.json().get('status') == 'pending'

    # Patch the order to set status -> 'sold'
    patch_payload = {"status": "sold"}
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)
    assert patch_resp.status_code == 200

    # Validate response message
    resp_json = patch_resp.json()
    assert isinstance(resp_json, dict)
    assert resp_json.get('message') == "Order and pet status updated successfully"

    # Verify the pet status has been updated to 'sold'
    pet_resp2 = api_helpers.get_api_data("/pets/0")
    assert pet_resp2.status_code == 200
    assert pet_resp2.json().get('status') == 'sold'
