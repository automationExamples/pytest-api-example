from jsonschema import validate
from copy import deepcopy
import pytest
from hamcrest import assert_that, contains_string, is_
import app as petstore_app


# Local schema for order response validation
ORDER_SCHEMA = {
    "type": "object",
    "required": ["id", "pet_id"],
    "properties": {
        "id": {"type": "string"},
        "pet_id": {"type": "integer"},
        "status": {"type": "string", "enum": ["available", "sold", "pending"]}
    }
}

VALID_STATUSES = ["available", "sold", "pending"]


@pytest.fixture
def sample_order(client):
    """Create an order for testing PATCH operations."""
    order_payload = {"pet_id": 0}
    resp = client.post("/store/order", json=order_payload)
    assert resp.status_code == 201, "Failed to create test order"
    return resp.get_json()


@pytest.fixture
def fresh_order(client):
    """
    Create a unique order with a new pet for isolation testing.
    
    This fixture creates a new pet first, then creates an order for it.
    Useful for tests that need independent test data.
    """
    # Find the next available pet ID
    max_pet_id = max(pet["id"] for pet in petstore_app.pets)
    new_pet_id = max_pet_id + 1
    
    # Create a new pet
    pet_payload = {
        "id": new_pet_id,
        "name": f"test-pet-{new_pet_id}",
        "type": "dog",
        "status": "available"
    }
    pet_resp = client.post("/pets/", json=pet_payload)
    assert pet_resp.status_code == 201, "Failed to create test pet"
    
    # Create an order for the new pet
    order_resp = client.post("/store/order", json={"pet_id": new_pet_id})
    assert order_resp.status_code == 201, "Failed to create test order"
    
    order = order_resp.get_json()
    validate(instance=order, schema=ORDER_SCHEMA)
    
    return {"order_id": order["id"], "pet_id": new_pet_id}


def test_patch_order_by_id(sample_order, client):
    """Update order status to sold."""
    order_id = sample_order["id"]
    response = client.patch(f"/store/order/{order_id}", json={"status": "sold"})
    assert response.status_code == 200
    assert response.get_json()["message"] == "Order and pet status updated successfully"
    
    response = client.patch(f"/store/order/{order_id}", json={"status": "pending"})
    assert response.status_code == 200
    assert response.get_json()["message"] == "Order and pet status updated successfully"


@pytest.mark.parametrize("status", VALID_STATUSES)
def test_patch_order_all_statuses(fresh_order, client, status):
    """Test updating order to each valid status and verify pet status changes."""
    order_id = fresh_order["order_id"]
    pet_id = fresh_order["pet_id"]
    response = client.patch(f"/store/order/{order_id}", json={"status": status})
    assert response.status_code == 200
    assert_that(response.get_json()["message"], is_("Order and pet status updated successfully"))
    assert petstore_app.orders[order_id]["status"] == status
    pet_response = client.get(f"/pets/{pet_id}")
    assert pet_response.status_code == 200
    assert_that(pet_response.get_json()["status"], is_(status))


def test_patch_order_404_unknown_order(client):
    """Verify PATCH fails gracefully for non-existent orders."""
    response = client.patch("/store/order/unknown-order-id", json={"status": "sold"})
    assert response.status_code == 404
    error_msg = response.get_json()["message"]
    assert_that(error_msg, contains_string("not found"))


@pytest.mark.parametrize("invalid_status", ["archived", "SOLD", "pending_review", ""])
def test_patch_order_400_invalid_status(fresh_order, client, invalid_status):
    """Test that invalid statuses return 400 error."""
    order_id = fresh_order["order_id"]
    
    response = client.patch(f"/store/order/{order_id}", json={"status": invalid_status})
    
    assert response.status_code == 400
    error_msg = response.get_json()["message"]
    assert_that(error_msg, contains_string("Invalid status"))
