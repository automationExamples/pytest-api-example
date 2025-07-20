from jsonschema import validate
import pytest
import schemas
import random
import string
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
# This fixture creates a new pet and returns its ID for use in the order creation
@pytest.fixture
def new_pet():
    pet_id = random.randint(1000, 9999)
    pet_name = ''.join(random.choices(string.ascii_letters, k=6))
    pet_type = random.choice(["cat", "dog", "fish", "hamster", "bird"])
    payload = {
        "id": pet_id,
        "name": pet_name,
        "type": pet_type,
        "status": "available"
    }

    test_pet_endpoint = "/pets/"
    response = api_helpers.post_api_data(test_pet_endpoint, payload)
    assert response.status_code == 201
    return pet_id

# This fixture creates a new order for the pet created and returns the order ID
@pytest.fixture
def new_order(new_pet):
    payload = {
        "pet_id": new_pet
    }

    test_order_endpoint = "/store/order"
    response = api_helpers.post_api_data(test_order_endpoint, payload)
    assert response.status_code == 201

    body = response.json()
    assert body["pet_id"] == new_pet
    validate(instance=body, schema=schemas.order)
    return response.json()["id"]

# This test asserts that the PATCH request to update the order status works correctly
def test_patch_order_200(new_order):
    patch_payload = {
        "status": "available"
    }

    response = api_helpers.patch_api_data(f"/store/order/{new_order}", patch_payload)

    assert response.status_code == 200
    assert_that(response.json()["message"], contains_string("Order and pet status updated successfully"))

# This test checks that the PATCH request returns a 400 error for an invalid status
def test_patch_order_error_400(new_order):
    patch_payload = {
        "status": "not for sale"  # Invalid status
    }

    response = api_helpers.patch_api_data(f"/store/order/{new_order}", patch_payload)
    assert response.status_code == 400

    expected_message = "Invalid status 'not for sale'. Valid statuses are available, sold, pending"
    assert expected_message in response.json().get("message", "")

# This test checks that the PATCH request returns a 404 error for a non-existent order
def test_patch_order_error_404():
    nonexistent_id = "99999999-x999-9x99-x9x9-xx99xxxxxx9x"
    patch_payload = {
        "status": "available"
    }

    response = api_helpers.patch_api_data(f"/store/order/{nonexistent_id}", patch_payload)
    assert response.status_code == 404

    expected_message = "Order not found"
    assert expected_message in response.json().get("message", "")

# This test checks that the PATCH request with case-sensitive status returns a 400 error
@pytest.mark.parametrize("bad_status", ["Available", "AVAILABLE", "SoLd"])
def test_patch_order_case_sensitive_status_400(new_order, bad_status):
    patch_payload = {"status": bad_status}

    response = api_helpers.patch_api_data(f"/store/order/{new_order}", patch_payload)
    assert response.status_code == 400

    expected_message = f"Invalid status '{bad_status}'. Valid statuses are available, sold, pending"
    assert expected_message in response.json().get("message", "")
