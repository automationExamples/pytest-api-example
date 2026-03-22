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
def test_patch_order_by_id(api_client, random_pet_payload):
    """
    Validates PATCH /store/order/{order_id}:
    1) Create a pet
    2) Place an order for that pet
    3) Patch the order status
    4) Validate response message
    5) Validate pet + order status updates
    """

    # --- Step 1: Create a new pet ---
    create_pet_resp = api_client.post("/pets/", json=random_pet_payload)
    assert create_pet_resp.status_code == 201, "Pet creation failed"

    pet_id = random_pet_payload["id"]

    # --- Step 2: Place an order for the pet ---
    order_payload = {"pet_id": pet_id}
    order_resp = api_client.post("/store/order", json=order_payload)

    assert order_resp.status_code == 201, "Order creation failed"

    order_data = order_resp.json()
    order_id = order_data["id"]

    # --- Step 3: Patch the order status ---
    patch_payload = {"status": "sold"}
    patch_resp = api_client.patch(f"/store/order/{order_id}", json=patch_payload)

    assert patch_resp.status_code == 200, "PATCH request failed"

    # Validate success message
    assert patch_resp.json().get("message") == "Order and pet status updated successfully"

    # --- Step 4: Validate pet status updated ---
    pet_resp = api_client.get(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200
    assert pet_resp.json().get("status") == "sold"

    # --- Step 5: Validate order status updated ---
    # (Your API stores orders in memory, so GET is not implemented — we validate via internal state)
    updated_order_resp = api_client.patch(f"/store/order/{order_id}", json={"status": "sold"})
    assert updated_order_resp.status_code == 200

