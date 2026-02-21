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

from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

# ── Fixture ────────────────────────────────────────────────────────────────────
@pytest.fixture
def create_order():
    """Create a fresh available pet and place an order for it."""
    import random
    pet_id = random.randint(10000, 99999)   

    # STEP 1 — create pet
    pet_payload = {
        "id": pet_id,
        "name": "testpet",
        "type": "dog",
        "status": "available"
    }
    pet_response = api_helpers.post_api_data("/pets/", pet_payload)
    assert pet_response.status_code in [200, 201], (
        f"Failed to create pet: {pet_response.status_code} {pet_response.text}"
    )

    # STEP 2 — place order
    order_response = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert order_response.status_code == 201, (
        f"Failed to create order: {order_response.status_code} {order_response.text}"
    )

    order_data = order_response.json()
    order_data["pet_id"] = pet_id   
    return order_data


# ── Tests ──────────────────────────────────────────────────────────────────────

def test_patch_order_by_id(create_order):
    """PATCH /store/order/{id} with a valid status returns 200 and success message."""
    order_id = create_order["id"]
    pet_id   = create_order["pet_id"]

    # STEP 3 — patch order
    response = api_helpers.patch_api_data(
        f"/store/order/{order_id}", {"status": "sold"}
    )

    # Validate response code
    assert_that(response.status_code, is_(200))

    # Validate response body against Order schema in schemas.py
    resp_json = response.json()
    validate(instance=resp_json, schema=schemas.order_update_response)

    # Validate success message
    assert_that(resp_json["message"], contains_string("Order and pet status updated successfully"))

    # Verify the pet status was actually updated to "sold"
    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_response.status_code, is_(200))
    assert_that(pet_response.json()["status"], is_("sold"))


def test_patch_order_to_available(create_order):
    """PATCH /store/order/{id} — status can be set to 'available'."""
    order_id = create_order["id"]
    pet_id   = create_order["pet_id"]

    response = api_helpers.patch_api_data(
        f"/store/order/{order_id}", {"status": "available"}
    )
    assert_that(response.status_code, is_(200))

    resp_json = response.json()
    validate(instance=resp_json, schema=schemas.order_update_response)
    assert_that(resp_json["message"], contains_string("Order and pet status updated successfully"))

    pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_response.json()["status"], is_("available"))


def test_patch_nonexistent_order_returns_404():
    """PATCH /store/order/{id} with a nonexistent order ID returns 404."""
    response = api_helpers.patch_api_data(
        "/store/order/nonexistent-id-00000", {"status": "sold"}
    )
    assert_that(response.status_code, is_(404))


def test_patch_invalid_status_returns_400(create_order):
    """PATCH with an invalid status value returns 400."""
    order_id = create_order["id"]
    pet_id   = create_order["pet_id"]

    # Record pet status before the bad PATCH
    pet_before = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_before.status_code, is_(200))
    status_before = pet_before.json()["status"]

    # Send invalid status
    response = api_helpers.patch_api_data(
        f"/store/order/{order_id}", {"status": "invalid_status"}
    )
    assert_that(response.status_code, is_(400))

    # Pet status should be unchanged after a rejected request
    pet_after = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_after.status_code, is_(200))
    assert_that(pet_after.json()["status"], is_(status_before))
