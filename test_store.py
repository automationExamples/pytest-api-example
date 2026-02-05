import api_helpers
from hamcrest import assert_that, contains_string


"""
Validate PATCH /store/order/{order_id}
No GET endpoint exists for orders — 405 is expected
"""
def test_patch_order_by_id():
    # Create order using available pet (id=0)
    create_response = api_helpers.post_api_data(
        "/store/order",
        {"pet_id": 0}
    )

    assert create_response.status_code == 201
    order_id = create_response.json()["id"]

    # Patch order
    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        {"status": "sold"}
    )

    assert patch_response.status_code == 200
    assert_that(
        patch_response.json()["message"],
        contains_string("Order and pet status updated successfully")
    )
