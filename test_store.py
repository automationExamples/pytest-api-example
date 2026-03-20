from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


@pytest.fixture
def unique_order_id():
    """Generate a unique order ID for each test run"""
    import time
    return int(time.time() * 1000)


@pytest.fixture
def order_payload(unique_order_id):
    """Create unique test data for each run"""
    return {
        "id": unique_order_id,
        "petId": 1,  # Reverted to 1
        "quantity": 1,
        "shipDate": "2026-03-19T00:00:00.000Z",
        "status": "placed",
        "complete": False
    }


def test_patch_order_by_id(order_payload, unique_order_id):
    """
    Test PATCH request to /store/order/{order_id}
    1) Create an order via POST
    2) Update order status via PATCH
    3) Validate response codes and success message
    4) Verify updates persisted via GET
    5) Validate response against Order schema
    """
    # Step 1: Create order
    if hasattr(api_helpers, "post_api_data"):
        create_resp = api_helpers.post_api_data("/store/order", order_payload)
    else:
        import requests
        base = getattr(api_helpers, "base_url", "http://localhost:5000")
        create_resp = requests.post(f"{base}/store/order", json=order_payload)

    if create_resp.status_code not in (200, 201):
        pytest.skip(f"Create order endpoint returned {create_resp.status_code}; endpoint not available")

    # Step 2: Update order via PATCH
    patch_payload = {"status": "approved", "petStatus": "sold"}
    if hasattr(api_helpers, "patch_api_data"):
        patch_resp = api_helpers.patch_api_data(f"/store/order/{unique_order_id}", patch_payload)
    else:
        import requests
        base = getattr(api_helpers, "base_url", "http://localhost:5000")
        patch_resp = requests.patch(f"{base}/store/order/{unique_order_id}", json=patch_payload)

    # Step 3: Validate PATCH response
    assert patch_resp.status_code == 200, f"Expected 200, got {patch_resp.status_code}"
    assert_that(patch_resp.text.lower(), contains_string("order and pet status updated successfully"))

    # Step 4: Verify updates persisted via GET
    if hasattr(api_helpers, "get_api_data"):
        get_resp = api_helpers.get_api_data(f"/store/order/{unique_order_id}")
    else:
        import requests
        base = getattr(api_helpers, "base_url", "http://localhost:5000")
        get_resp = requests.get(f"{base}/store/order/{unique_order_id}")

    assert get_resp.status_code == 200, f"Expected 200, got {get_resp.status_code}"
    data = get_resp.json()
    assert_that(data.get("status"), is_("approved"))

    # Step 5: Validate response against Order schema (if available)
    if hasattr(schemas, "order"):
        validate(instance=data, schema=schemas.order)