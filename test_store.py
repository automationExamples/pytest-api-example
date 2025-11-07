from jsonschema import validate
import pytest
import schemas
import api_helpers
import requests
import random
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.fixture()
def order_setup():
    # Create random pet id
    pet_id = random.randint(1, 100)
    pet_payload = {
        "id": pet_id,
        "name": "snowball",
        "type": "cat",
        "status": "available"
    }

    # Post pet with the pet payload and verify success
    pet_response = requests.post("http://localhost:5000/pets/", json=pet_payload)
    assert pet_response.status_code in (200, 201)

    order_payload = {
        "pet_id": pet_id,
    }
    # Post order with order payload and verify success
    order_response = api_helpers.post_api_data("/store/order", order_payload)
    assert order_response.status_code in (200, 201)
    
    # Yield order_id
    order = order_response.json()
    order_id = order["id"]

    yield order_id
    
    # Clean up previous pet/order ids
    requests.delete(f"http://localhost:5000/pets/{pet_id}")
    requests.delete(f"http://localhost:5000/store/order/{order_id}")

@pytest.mark.parametrize("status", ["available", "pending", "sold"])
def test_patch_order_by_id_200(order_setup, status):
    endpoint = f"/store/order/{order_setup}"
    new_payload = {"status": status}

    # Patch new status data
    response = api_helpers.patch_api_data(endpoint, new_payload)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    # Verify success message received 
    patch_response = response.json()
    assert "Order and pet status updated successfully" in patch_response["message"]

def test_patch_order_by_id_400(order_setup):
    endpoint = f"/store/order/{order_setup}"

    # Provide invalid status
    bad_payload = {"status": "not_available"}

    response = api_helpers.patch_api_data(endpoint, bad_payload)
    
    # Verify error code 400 is received 
    assert response.status_code == 400, f"Expected 400, got {response.status_code}"

def test_patch_order_by_id_404():
    # Provide integer id instead of string
    bad_id = 0
    endpoint = f"/store/order/{bad_id}"

    payload = {"status": "available"}

    response = api_helpers.patch_api_data(endpoint, payload)

    # Verify error code 404 is received
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"

