import time
import api_helpers
from hamcrest import assert_that, contains_string, is_


def test_patch_order_by_id():
    # 1) Create a unique available pet (test-owned data)
    pet_id = int(time.time() * 1000)  # ms timestamp to avoid collisions

    create_pet_payload = {
        "id": pet_id,
        "name": f"pet-{pet_id}",
        "type": "dog",
        "status": "available",
    }

    create_pet_resp = api_helpers.post_api_data("/pets", create_pet_payload)
    assert create_pet_resp.status_code in (200, 201), create_pet_resp.text

    # 2) Place an order for that pet (API expects snake_case pet_id)
    post_resp = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert post_resp.status_code in (200, 201), post_resp.text

    order_id = post_resp.json()["id"]

    # 3) Patch order to sold
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})
    assert patch_resp.status_code == 200, patch_resp.text

    resp_json = patch_resp.json()

    # 4) Validate success message
    assert_that(
        resp_json.get("message", ""),
        contains_string("Order and pet status updated successfully"),
    )

    # 5) Verify pet status is now sold
    pet_resp = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert pet_resp.status_code == 200, pet_resp.text
    assert_that(pet_resp.json().get("status"), is_("sold"))
    