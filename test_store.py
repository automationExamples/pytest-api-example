from jsonschema import validate
import pytest
from hamcrest import assert_that, contains_string, is_
import app as petstore_app

VALID_PET_STATUSES = ["available", "sold", "pending"]

# Local schema keeps order-response validation in the test scope without editing shared contracts.
ORDER_SCHEMA = {
    "type": "object",
    "required": ["id", "pet_id"],
    "properties": {
        "id": {"type": "string"},
        "pet_id": {"type": "integer"},
        "status": {"type": "string", "enum": VALID_PET_STATUSES},
    },
}


@pytest.fixture
def created_order(client):
    # Create unique data so each PATCH test works with its own order lifecycle.
    pet_id = max(pet["id"] for pet in petstore_app.pets) + 1
    pet_payload = {
        "id": pet_id,
        "name": f"pet-{pet_id}",
        "type": "dog",
        "status": "available",
    }

    pet_response = client.post("/pets/", json=pet_payload)
    assert pet_response.status_code == 201

    order_response = client.post("/store/order", json={"pet_id": pet_id})
    assert order_response.status_code == 201

    order = order_response.get_json()
    validate(instance=order, schema=ORDER_SCHEMA)

    return {"order_id": order["id"], "pet_id": pet_id}

# Verifies PATCH updates both the order status and the related pet status for valid values.
@pytest.mark.parametrize("status", VALID_PET_STATUSES)
def test_patch_order_by_id(client, created_order, status):
    order_id = created_order["order_id"]
    pet_id = created_order["pet_id"]

    response = client.patch(f"/store/order/{order_id}", json={"status": status})

    assert response.status_code == 200
    assert_that(
        response.get_json()["message"],
        is_("Order and pet status updated successfully"),
    )
    assert_that(petstore_app.orders[order_id]["status"], is_(status))

    pet_response = client.get(f"/pets/{pet_id}")
    assert pet_response.status_code == 200
    assert_that(pet_response.get_json()["status"], is_(status))


# Verifies PATCH returns 404 when the requested order does not exist.
def test_patch_order_by_id_404_unknown_order_id(client):
    response = client.patch("/store/order/unknown-order-id", json={"status": "sold"})

    assert response.status_code == 404
    assert_that(response.get_json()["message"], contains_string("Order not found"))


# Verifies unsupported status strings are rejected with a 400 response.
def test_patch_order_by_id_400_invalid_status(client, created_order):
    order_id = created_order["order_id"]

    response = client.patch(f"/store/order/{order_id}", json={"status": "archived"})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("Invalid status"))


# Verifies non-string or invalid JSON status values are rejected with a 400 response.
@pytest.mark.parametrize("status", [True, False, 1, 0, [], {}, None])
def test_patch_order_by_id_400_invalid_status_types(client, created_order, status):
    order_id = created_order["order_id"]

    response = client.patch(f"/store/order/{order_id}", json={"status": status})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("Invalid status"))


# Verifies a rejected PATCH should not mutate stored order state; currently blocked by a known defect.
@pytest.mark.xfail(
    strict=True,
    reason="Known defect: invalid PATCH status mutates the stored order before validation fails.",
)
def test_patch_order_by_id_invalid_status_does_not_mutate_order(client, created_order):
    order_id = created_order["order_id"]

    response = client.patch(f"/store/order/{order_id}", json={"status": "archived"})

    assert response.status_code == 400
    # A rejected request should not leave side effects in persisted state.
    assert "status" not in petstore_app.orders[order_id]


# Verifies a missing required status should return 400; currently blocked by a known defect.
@pytest.mark.xfail(
    strict=True,
    reason="Known defect: PATCH /store/order/{order_id} raises KeyError for missing status instead of returning 400.",
)
def test_patch_order_by_id_400_missing_status(client, created_order):
    order_id = created_order["order_id"]

    response = client.patch(f"/store/order/{order_id}", json={})

    assert response.status_code == 400
    assert_that(response.get_json()["message"], contains_string("status"))
