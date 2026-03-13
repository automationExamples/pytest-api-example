from jsonschema import validate
import pytest
import api_helpers
import uuid
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def order_payload():
    return {
        "id": int(uuid.uuid4().int % 100000),
        "pet_Id": 10,
        "quantity": 1,
        "shipDate": "2026-03-12T10:00:00.000Z",
        "status": "placed",
        "complete": False
    }

from jsonschema import validate

def test_patch_order_by_id():

    # pre-requisite - create order with VALID payload
    create_payload = {
        "pet_id": 0   # must be AVAILABLE pet
    }

    create_response = api_helpers.post_api_data("/store/order", create_payload)
    assert create_response.status_code == 201, create_response.text

    order_data = create_response.json()
    order_id = order_data["id"]

    # next — patch order
    patch_payload = {
        "status": "sold"
    }

    patch_response = api_helpers.patch_api_data(
        f"/store/order/{order_id}",
        patch_payload
    )

    # Asserting for the 200 response code
    assert patch_response.status_code == 200, patch_response.text

    # validating the message in patch response
    patch_data = patch_response.json()
    assert patch_data["message"] == "Order and pet status updated successfully"