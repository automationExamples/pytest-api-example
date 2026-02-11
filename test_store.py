from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string

def test_patch_order_by_id():
    # Step 1: Ensure a pet exists and is available
    pet_id = 0  # choose an existing pet
    api_helpers.patch_api_data(f"/pets/{pet_id}", {"status": "available"})

    # Step 2: Create an order
    order_payload = {"pet_id": pet_id}
    order_response = api_helpers.post_api_data("/store/order", order_payload)
    assert order_response.status_code == 201, f"Order creation failed: {order_response.text}"
    order_id = order_response.json()["id"]

    # Step 3: PATCH the order with a valid status
    patch_payload = {"status": "sold"}  # must be one of available, sold, pending
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)
    assert patch_response.status_code == 200, f"PATCH failed: {patch_response.text}"

    # Step 4: Validate response
    body = patch_response.json()
    assert "message" in body
    assert "Order and pet status updated successfully" in body["message"]
