from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

def test_patch_order_by_id():
    # 1. (Optional) Create a new order to patch (create necessary test data)
    order_data = {
        "id": 12345,
        "petId": 12,
        "quantity": 1,
        "status": "placed"
    }
    import json
    create_res = api_helpers.post_api_data("/store/order", data=json.dumps(order_data))
    assert create_res.status_code == 200

    # 2. Send a PATCH request to update pet and order status
    patch_data = {
        "status": "delivered"
    }
    patch_res = api_helpers.patch_api_data(f"/store/order/{order_data['id']}", json=patch_data)
    assert patch_res.status_code == 200

    # 3. Verify response contains the required message
    response_json = patch_res.json()
    assert "message" in response_json
    assert_that(response_json["message"], contains_string("Order and pet status updated successfully"))

    # 4. (Optional) Validate order model schema if available
    # validate(instance=response_json["order"], schema=schemas.order)