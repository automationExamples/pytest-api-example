import api_helpers
from hamcrest import assert_that, contains_string


def test_patch_order_by_id_not_found():
    """
    PATCH should return 404 for non-existent order
    and be reusable across runs
    """
    order_id = 999999999

    payload = {
        "status": "completed"
    }

    response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        payload
    )

    assert response.status_code == 404

    # Validate error message if present
    if response.headers.get("Content-Type", "").startswith("application/json"):
        body = response.json()
        assert "message" in body
