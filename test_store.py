import time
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

ORDER_SCHEMA = {
    "type": "object",
    "required": ["id", "pet_id"],
    "properties": {
        "id": {"type": "string"},
        "pet_id": {"type": "integer"},
        # status may or may not be present depending on payload; keep optional
        "status": {"type": "string"},
    },
}
@pytest.fixture()
def unique_pet_payload():
    """
    Creates an AVAILABLE pet so /store/order works.
    """
    pet_id = int(time.time())
    payload = {
        "id": pet_id,
        "name": f"testpet-{pet_id}",
        "type": "dog",
        "status": "available",
    }
    return payload

def test_patch_order_by_id(unique_pet_payload):
    create_pet_resp = api_helpers.post_api_data("/pets/", unique_pet_payload)
    assert_that(create_pet_resp.status_code, is_(201))

    # Validate created pet schema
    validate(instance=create_pet_resp.json(), schema=schemas.pet)

    pet_id = unique_pet_payload["id"]

    # 2) Place a new order for that pet (creates order + flips pet to pending)
    place_order_resp = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
    assert_that(place_order_resp.status_code, is_(201))

    order_json = place_order_resp.json()
    validate(instance=order_json, schema=ORDER_SCHEMA)
    assert_that(order_json["pet_id"], is_(pet_id))

    order_id = order_json["id"]

    # Sanity check: pet should now be pending after placing order
    pet_after_order = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_after_order.status_code, is_(200))
    assert_that(pet_after_order.json()["status"], is_("pending"))

    # 3) PATCH update order status (e.g., sold)
    patch_resp = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})
    assert_that(patch_resp.status_code, is_(200))

    msg_json = patch_resp.json()
    assert "message" in msg_json
    assert_that(msg_json["message"], contains_string("updated successfully"))

    # 4) Validate pet status updated to sold
    pet_after_patch = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert_that(pet_after_patch.status_code, is_(200))
    assert_that(pet_after_patch.json()["status"], is_("sold"))
    pass
