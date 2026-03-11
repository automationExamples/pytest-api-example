from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def create_available_pet():
    test_endpoint = "/pets/"
    payload = {
        "id": 101,
        "name": "TestPet",
        "type": "dog",
        "status": "available"
    }

    response = api_helpers.post_api_data(test_endpoint, payload)

    assert response.status_code == 201, f"Failed to create pet: {response.text}"

    return response.json()["id"]

@pytest.fixture
def create_order(create_available_pet):
    pet_id = create_available_pet
    test_endpoint = "/store/order"

    payload = {
        "pet_id": pet_id
    }

    response = api_helpers.post_api_data(test_endpoint, payload)

    assert response.status_code == 201, f"POST /store/order failed: {response.text}"

    return response.json()["id"]

def test_patch_order_by_id(create_order):
    order_id = create_order
    test_endpoint = f"/store/order/{order_id}"

    payload = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, payload)

    assert response.status_code == 200

    data = response.json()

    assert_that(
        data["message"],
        contains_string("Order and pet status updated successfully")
    )