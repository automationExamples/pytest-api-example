from jsonschema import validate
import pytest
import uuid
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

# Used @pytest.fixture to create a unique order for each test run and create a new available pet if none are found
# Places an order for that pet, which sets the pet status to "pending"
# Imported and used uuid to create unique pet names
# Validates the response codes and messages
# Validates the order and pet status updates
# Created order schema and validated it in the test
# Validates the response message "Order and pet status updated successfully"
# Creates a fresh order tied to an *available* pet for each test run
@pytest.fixture
def new_order():
    # 1) Try to find an available pet
    resp = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    assert resp.status_code == 200, f"findByStatus failed: {resp.status_code} {resp.text}"
    pets = resp.json()

    if not pets:
        # 2) No available pets? Create one with a fresh id
        all_resp = api_helpers.get_api_data("/pets/")
        assert all_resp.status_code == 200, f"list pets failed: {all_resp.status_code} {all_resp.text}"
        all_pets = all_resp.json()
        next_id = (max([p["id"] for p in all_pets]) + 1) if all_pets else 0

        new_pet = {
            "id": next_id,
            "name": f"auto-{uuid.uuid4().hex[:6]}",
            "type": "dog",                # valid per schema
            "status": "available"         # must be available to place order
        }
        create_resp = api_helpers.post_api_data("/pets/", new_pet)
        assert create_resp.status_code == 201, f"create pet failed: {create_resp.status_code} {create_resp.text}"
        pet_id = create_resp.json()["id"]
    else:
        pet_id = pets[0]["id"]

    # 3) Place an order for that pet (this will set pet status -> pending)
    order_resp = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert order_resp.status_code == 201, f"Order create failed: {order_resp.status_code} {order_resp.text}"
    order = order_resp.json()
    validate(instance=order, schema=schemas.order)
    assert "id" in order and order["pet_id"] == pet_id

    return {"order_id": order["id"], "pet_id": pet_id}


@pytest.mark.parametrize("new_status", ["pending", "sold", "available"])
def test_patch_order_by_id(new_order, new_status):
    """PATCH /store/order/{order_id} updates both the order and the pet status."""
    order_id = new_order["order_id"]
    pet_id = new_order["pet_id"]

    # Patch the order's status
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": new_status})
    assert patch_resp.status_code == 200, f"Patch failed: {patch_resp.status_code} {patch_resp.text}"
    body = patch_resp.json()
    assert body.get("message") == "Order and pet status updated successfully"

    # Verify the pet reflects the new status
    pet_resp = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200
    pet = pet_resp.json()
    assert pet.get("status") == new_status