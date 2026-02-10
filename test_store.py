import time
import api_helpers
from hamcrest import assert_that, is_


def _create_order():
    """
    Creates a new order so we have a real order_id to PATCH.
    This avoids relying on pre-seeded orders (your API currently has none).
    """
    order_id = str(int(time.time()))  # unique id each run

    # Many training APIs accept these keys.
    # If your API expects snake_case, we include both styles.
    payload = {
        "order_id": order_id,   # snake_case
        "id": order_id,         # common alt
        "pet_id": 1,            # snake_case
        "petId": 1,             # camelCase
        "status": "placed",
        "quantity": 1
    }

    resp = api_helpers.post_api_data("/store/order", payload)

    # Some APIs return 200 or 201
    assert resp.status_code in (200, 201), f"POST /store/order failed: {resp.status_code} {resp.text}"

    body = resp.json()

    # Extract order id from response if provided, else use our generated id
    created_id = None
    if isinstance(body, dict):
        created_id = body.get("order_id") or body.get("id") or body.get("orderId")

    return str(created_id or order_id)


def test_patch_order_by_id():
    # 1) Create an order first
    order_id = _create_order()

    # 2) PATCH /store/order/{order_id}
    patch_endpoint = f"/store/order/{order_id}"
    payload = {
        "orderStatus": "approved",
        "petStatus": "sold"
    }

    patch_resp = api_helpers.patch_api_data(patch_endpoint, payload)

    assert patch_resp.status_code == 200, f"PATCH failed: {patch_resp.status_code} {patch_resp.text}"

    patch_body = patch_resp.json()

    # 3) Validate response message
    assert_that(patch_body.get("message"), is_("Order and pet status updated successfully"))
