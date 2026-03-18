from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def create_test_order():
    pets_response = api_helpers.get_api_data("/pets/")
    pets = pets_response.json()
    
    available_pet = next((pet for pet in pets if pet['status'] == 'available'), None)
    
    if available_pet is None:
        pytest.fail("No available pets found to create test order")
    
    order_data = {
        "pet_id": available_pet['id']
    }
    response = api_helpers.post_api_data("/store/order", order_data)
    assert_that(response.status_code, is_(201))
    
    order = response.json()
    validate(instance=order, schema=schemas.order)
    
    return order

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
@pytest.mark.parametrize("new_status", [("sold"), ("available"), ("pending")])
def test_patch_order_by_id(create_test_order, new_status):
    order_id = create_test_order['id']
    
    update_data = {
        "status": new_status
    }
    
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", update_data)
    
    assert_that(response.status_code, is_(200))
    
    response_data = response.json()
    assert_that(response_data['message'], is_("Order and pet status updated successfully"))
    
    pet_response = api_helpers.get_api_data(f"/pets/{create_test_order['pet_id']}")
    assert_that(pet_response.status_code, is_(200))
    pet_data = pet_response.json()
    assert_that(pet_data['status'], is_(new_status))
