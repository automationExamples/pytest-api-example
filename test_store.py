import pytest
import requests
import random
import schema_helpers
from schemas import pet, order, order_update # assumes your schemas.py has order and order_update
import schema_helpers
from schema_helpers import safe_json
import string

BASE_URL = "http://127.0.0.1:5000/"  # Replace with your API base URL

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

@pytest.fixture
def create_random_order():
    #create a random pet
    pet_id = random.randint(1000, 99999)
    pet_name = "pet_" + "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    pet_data = {
        "id": pet_id,
        "name": pet_name,
        "type": "cat",
        "status": "available"
    }

    resp_pet = requests.post(f"{BASE_URL}/pets", json=pet_data)
    assert resp_pet.status_code in (200, 201), f"Pet creation failed: {resp_pet.content}"

    #create a random order for this pet
    order_id = "order_" + "".join(random.choices(string.digits, k=5))
    order_data = {
        "id": order_id,
        "pet_id": pet_id
    }

    resp_order = requests.post(f"{BASE_URL}/store/order", json=order_data)
    assert resp_order.status_code in (200, 201), f"Order creation failed: {resp_order.content}"

    #validate order schema
    order_schema = {
        "type": "object",
        "required": ["pet_id"],
        "properties": {
            "id": {"type": "string"},
            "pet_id": {"type": "integer"}
        }
    }
    schema_helpers.validate_schema(resp_order.json(), order_schema)

    yield order_id, pet_id

    #delete the order and pet
    requests.delete(f"{BASE_URL}/store/order/{order_id}")
    requests.delete(f"{BASE_URL}/pets/{pet_id}")


def test_patch_order_to_available(create_random_order):
  
    order_id, pet_id = create_random_order
    patch_data = {"status": "available"}

    #send PATCH request
    #NOTE: this line quietly fails, unsure of cause
    resp = requests.patch(f"{BASE_URL}/store/order/{order_id}", json=patch_data)
    assert resp.status_code == 200, f"PATCH failed: {resp.content}"

    resp_json = resp.json()

    #validate message
    assert resp_json.get("message") == "Order and pet status updated successfully"

    #validate schema
    schema_helpers.validate_schema(resp_json, order_update)

    #validate updated status
    assert resp_json.get("status") == "available"