import pytest
import api_helpers
import uuid
import time

@pytest.fixture
def unique_order():
    """
    Fixture to create a unique order for each test run.
    Finds an available pet, creates an order for it, yields the order data,
    and handles cleanup (if delete endpoint existed, but here we just ensure tests are isolated).
    """
    # 1. Create a brand new pet with a unique ID
    # Use timestamp to ensure ID is unique
    new_pet_id = int(time.time() * 1000)
    
    pet_payload = {
        "id": new_pet_id,
        "name": f"test-pet-{new_pet_id}",
        "type": "dog",
        "status": "available"
    }
    
    create_response = api_helpers.post_api_data("/pets", pet_payload)
    assert create_response.status_code == 201

    # 2. Create an order for THIS specific pet
    order_endpoint = "/store/order"
    order_payload = {
        "pet_id": new_pet_id
    }
    
    response = api_helpers.post_api_data(order_endpoint, order_payload)
    assert response.status_code == 201
    
    order_data = response.json()
    
    yield order_data
    
    # Teardown: In a real app we might delete the order here
    # api_helpers.delete_api_data(f"/store/order/{order_data['id']}")
    pass
