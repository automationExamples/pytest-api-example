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
    # Find an available pet
    available_pets = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"}).json()
    assert len(available_pets) > 0, "No available pets to create order"
    pet_id = available_pets[0]["id"]

    # Create new order
    create_endpoint = "/store/order"
    new_order_payload = {"pet_id": pet_id}
    create_response = api_helpers.post_api_data(create_endpoint, new_order_payload)
    assert create_response.status_code == 201, f"Order creation failed: {create_response.text}"

    order_data = create_response.json()
    order_id = order_data["id"]

    # PATCH request to update order status
    patch_endpoint = f"/store/order/{order_id}"
    patch_payload = {"status": "available"}
    patch_response = api_helpers.patch_api_data(patch_endpoint, patch_payload)
    assert patch_response.status_code == 200, f"PATCH failed: {patch_response.text}"

    # Verify PATCH success from response body
    try:
        patch_data = patch_response.json()
        # If API returns order object with 'status'
        if "status" in patch_data:
            assert patch_data["status"] == "available", "Order status not updated correctly"
        # If API returns only message string
        else:
            assert "Order and pet status updated successfully" in patch_response.text
    except Exception:
        # Fallback: at least ensure response text contains success message
        assert "Order and pet status updated successfully" in patch_response.text