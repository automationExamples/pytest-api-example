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

@pytest.fixture
def create_test_order():
    """
    This ensures test isolation and creates fresh test data.
    """
    # First, create a pet to associate with the order
    pet_endpoint = "/pets"
    pet_data = {
        "name": "Test Dog for Order",
        "type": "dog",
        "status": "available"
    }
    pet_response = api_helpers.post_api_data(pet_endpoint, pet_data)
    assert pet_response.status_code == 201
    pet_id = pet_response.json()['id']
    
    # Create an order with the pet
    order_endpoint = "/store/order"
    order_data = {
        "petId": pet_id,
        "quantity": 1,
        "status": "placed"
    }
    order_response = api_helpers.post_api_data(order_endpoint, order_data)
    assert order_response.status_code == 201
    order = order_response.json()
    
    # Return both order and pet IDs for use in test
    yield {
        "order_id": order['id'],
        "pet_id": pet_id,
        "order": order
    }
    

def test_patch_order_by_id(create_test_order):
    """
    Validates that order and pet status can be updated successfully
    """
    test_data = create_test_order
    order_id = test_data['order_id']
    pet_id = test_data['pet_id']
    test_endpoint = f"/store/order/{order_id}"
    patch_data = {
        "status": "approved"
    }    
    response = api_helpers.patch_api_data(test_endpoint, patch_data)
    assert response.status_code == 200
    response_data = response.json()
    
    assert_that(response_data.get('message'), 
                is_("Order and pet status updated successfully"))
    
    assert_that(response_data['order']['id'], is_(order_id))
    assert_that(response_data['order']['status'], is_("approved"))
    assert_that(response_data['order']['petId'], is_(pet_id))
    
    validate(instance=response_data['order'], schema=schemas.order)
    
    get_response = api_helpers.get_api_data(f"/store/order/{order_id}")
    assert get_response.status_code == 200
    assert_that(get_response.json()['status'], is_("approved"))


@pytest.mark.parametrize("invalid_id", [
    (999999),      # dummy
    (0),           # Invalid ID 
    (-12),          # Negative ID
])
def test_patch_order_by_id_404(invalid_id):
    """
    Should return 404 for non-existent orders
    """
    test_endpoint = f"/store/order/{invalid_id}"
    patch_data = {
        "status": "approved"
    }
    
    response = api_helpers.patch_api_data(test_endpoint, patch_data)
    
    assert response.status_code == 404


@pytest.mark.parametrize("invalid_status", [
    ("invalid_status"),
    (""),
    (None),
])
def test_patch_order_invalid_status_400(create_test_order, invalid_status):
    """
    Should return 400 for invalid data
    """
    order_id = create_test_order['order_id']
    test_endpoint = f"/store/order/{order_id}"
    patch_data = {
        "status": invalid_status
    }
    
    response = api_helpers.patch_api_data(test_endpoint, patch_data)
    
    assert response.status_code == 400