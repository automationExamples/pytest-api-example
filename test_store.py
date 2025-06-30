from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import random

def create_available_pet():
    # Helper to create a unique available pet
    pet_id = random.randint(10000, 99999)
    pet_data = {
        "id": pet_id,
        "name": f"pet_{pet_id}",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets/", pet_data)
    assert response.status_code == 201
    return pet_data

@pytest.fixture
def new_order():
    # Create a new pet and place an order for it
    pet = create_available_pet()
    order_data = {
        "pet_id": pet["id"]
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201
    return response.json(), pet

def test_patch_order_by_id(new_order):
    order, pet = new_order
    order_id = order["id"]
    patch_data = {
        "status": "sold"
    }
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert response.status_code == 200
    response_json = response.json()
    assert response_json["message"] == "Order and pet status updated successfully"
    validate(instance=response_json, schema=schemas.order)
