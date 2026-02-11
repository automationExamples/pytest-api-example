from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

def test_patch_order_by_id():
    pet_id = 2  

    # 1) Place an order 
    create_endpoint = "/store/order"
    create_payload = {"pet_id": pet_id}

    create_resp = api_helpers.post_api_data(create_endpoint, create_payload)
    assert create_resp.status_code == 201

    created_order = create_resp.json()
    order_id = created_order["id"]
    assert order_id is not None

    # 2) Update order 
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {"status": "sold"}

    patch_resp = api_helpers.patch_api_data(patch_endpoint, patch_payload)
    assert patch_resp.status_code == 200

    body = patch_resp.json()
    assert_that(body.get("message", ""), is_("Order and pet status updated successfully"))

    # 3) Validation
    pet_resp = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200
    assert pet_resp.json()["status"] == "sold"