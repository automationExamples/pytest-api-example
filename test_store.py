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
def test_patch_order_by_id(auth_headers):
    create_payload = {
        "pet_id": 1,
        "quantity": 1,
        "status": "pending"
    }
    post_response = api_helpers.post_api_data("/store/order",create_payload,auth_headers)

    assert post_response.status_code == 201

    order_data = post_response.json()
    order_id = order_data["id"]

    update_payload = {
        "status": "sold"
    }

    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        update_payload,
        auth_headers
    )

    assert patch_response.status_code == 200
    assert patch_response.json()["message"] == \
        "Order and pet status updated successfully"
