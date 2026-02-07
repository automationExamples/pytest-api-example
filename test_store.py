from jsonschema import validate
import pytest
import schemas
import api_helpers
import requests
from hamcrest import assert_that, contains_string, is_

#Updated by AMS on 2024-06-01
SUCCESS_MSG = "Order and pet status updated successfully"


def _get_available_pet_id() -> int:
    """
    Find an available pet id to use for creating an order.
    """
    resp = api_helpers.get_api_data("/pets/findByStatus", params={"status": "available"})
    assert_that(resp.status_code, is_(200))

    pets = resp.json()
    if not isinstance(pets, list) or len(pets) == 0:
        pytest.skip("No available pets returned from /pets/findByStatus?status=available")

    # pick the first pet that has an integer id
    for pet in pets:
        if isinstance(pet, dict) and isinstance(pet.get("id"), int):
            return pet["id"]

    pytest.skip("No available pets with a valid integer 'id' were found.")


def _create_order_json(pet_id: int) -> dict:
    """
    Creates an order using application/json only.
    This API expects 'pet_id' (snake_case), not 'petId'.
    """
    url = f"{api_helpers.base_url}/store/order"
    payload = {"pet_id": pet_id}

    resp = requests.post(url, json=payload)  # Content-Type: application/json
    try:
        body = resp.json()
    except Exception:
        body = resp.text

    # Create commonly returns 200 or 201
    if resp.status_code not in (200, 201):
        raise AssertionError(f"POST /store/order failed. status={resp.status_code}, body={body}, payload={payload}")

    if not isinstance(body, dict):
        raise AssertionError(f"Expected created order JSON object, got: {body}")

    return body


@pytest.fixture
def created_order():
    """
    Optional fixture: create unique test data per run.
    1) Find an available pet
    2) Create an order for that pet
    3) validate Order schema
    """
    available_pet_id = _get_available_pet_id()
    order_obj = _create_order_json(pet_id=available_pet_id)

    # Optional: validate created order matches schemas.order if you added it
    if hasattr(schemas, "order"):
        validate(instance=order_obj, schema=schemas.order)

    return order_obj


'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.mark.parametrize("new_status", ["available", "pending", "sold"])
def test_patch_order_by_id(created_order, new_status):
    # --- Arrange ---
    assert "id" in created_order, f"Created order missing 'id': {created_order}"
    order_id = created_order["id"]

    # PATCH body per swagger: OrderUpdate only includes status
    patch_payload = {"status": new_status}

    # --- Act ---
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)

    # --- Assert: response code ---
    assert_that(response.status_code, is_(200))

    data = response.json()

    # --- Assert: exact success message ---
    if isinstance(data, dict) and "message" in data:
        assert_that(data["message"], is_(SUCCESS_MSG))
    else:
        assert_that(str(data), contains_string(SUCCESS_MSG))

    # --- Assert: values when present (API-dependent) ---
    if isinstance(data, dict):
        if "status" in data:
            assert_that(data["status"], is_(new_status))
        if "id" in data:
            assert_that(data["id"], is_(order_id))
        if "order" in data and isinstance(data["order"], dict):
            if hasattr(schemas, "order"):
                validate(instance=data["order"], schema=schemas.order)
            if "id" in data["order"]:
                assert_that(data["order"]["id"], is_(order_id))
            if "status" in data["order"]:
                assert_that(data["order"]["status"], is_(new_status))
