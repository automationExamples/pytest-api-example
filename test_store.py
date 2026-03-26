import pytest
import api_helpers
import schemas
import random
from hamcrest import assert_that, contains_string, is_





@pytest.fixture
def create_order():
    """Create a unique test order before each test and return its data."""
    
    
    response = api_helpers.get_api_data("/pets/")
    assert response.status_code == 200, f"Failed to get the list of pets : {response.text}"
    response_body = response.json()
    id_list = [item["id"] for item in response_body]

    pet_names = ["snowball", "ranger", "flippy", "arnold", "buddy", "bella"]
    pet_types = ["cat", "dog", "fish", "doggy", "hamster", "bird"]

    name = random.choice(pet_names)
    pet_type = random.choice(pet_types)

    while True:
        order_id = random.randint(10000, 99999)
        if order_id not in id_list:
            break
    
    pet_data = {
        "id": order_id,
        "name": name,
        "type": pet_type,
        "status": "available"
    }
    #import pdb;pdb.set_trace()
    response = api_helpers.post_api_data("/pets/", data=pet_data)
    assert response.status_code == 201, f"Failed to create an order entry: {response.text}"

    order_data = {
        "pet_id": order_id
    }
    # Create order via POST API
    response = api_helpers.post_api_data("/store/order", data=order_data)
    assert response.status_code == 201, f"Failed to create order: {response.text}"

    # Provide the order data to the test
    yield response.json()


def test_patch_order_by_id(create_order):
    order_id = create_order["id"]
    payload={"status" : "sold"}
    url = f"/store/order/{order_id}"
    response = api_helpers.patch_api_data(url, data=payload)
    assert response.status_code == 200
    output = response.json()
    assert output['message'] == "Order and pet status updated successfully"


