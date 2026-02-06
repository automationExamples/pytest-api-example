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
    pets_response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    assert pets_response.status_code == 200, (
        f"Failed to fetch available pets. Status={pets_response.status_code}, Body={pets_response.text}"
    )

    available_pets = pets_response.json()
    assert isinstance(available_pets, list) and available_pets, "No available pets found to place an order"

    pet_id = available_pets[0]["id"]

    create_payload = {"pet_id": pet_id}
    create_response = api_helpers.post_api_data("/store/order", create_payload)

    assert create_response.status_code == 201, (
        f"Order creation failed. Status={create_response.status_code}, Body={create_response.text}"
    )

    order_data = create_response.json()
    assert "id" in order_data, f"Order ID missing in response: {order_data}"
    order_id = order_data["id"]

    patch_payload = {"status": "sold"}
    patch_response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)

    assert patch_response.status_code == 200, (
        f"PATCH failed. Status={patch_response.status_code}, Body={patch_response.text}"
    )

    expected_message = "Order and pet status updated successfully"

    try:
        patch_json = patch_response.json()
        assert_that(patch_json.get("message", ""), contains_string(expected_message))
    except Exception:
        assert_that(patch_response.text, contains_string(expected_message))

    invalid_patch_payload = {"status": "not_valid_status"}
    invalid_patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}", invalid_patch_payload
    )

    assert invalid_patch_response.status_code == 400, (
        f"Expected 400 for invalid status, got {invalid_patch_response.status_code}. "
        f"Body={invalid_patch_response.text}"
    )
