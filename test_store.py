from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
Test the PATCH request /store/order/{order_id}
- Uses @pytest.fixture (unique_order) to create unique test data for each run
- Validates the response against the 'Order' model in schemas.py
- Validates response codes, values, and messages
'''
def test_patch_order_by_id(unique_order):
    # Get the order ID from the fixture data
    order_id = unique_order['id']
    
    # Verify the order matches the schema
    validate(instance=unique_order, schema=schemas.order)
    
    # Now PATCH the order to update status to 'sold'
    patch_endpoint = f"/store/order/{order_id}"
    patch_data = {
        "status": "sold"
    }
    
    patch_response = api_helpers.patch_api_data(patch_endpoint, patch_data)
    
    # Validate response code is 200
    assert patch_response.status_code == 200
    
    # Validate response message
    response_data = patch_response.json()
    assert_that(response_data['message'], is_("Order and pet status updated successfully"))
    
    # Optionally verify the pet's status was updated
    pet_id = unique_order['pet_id']
    verify_pet_response = api_helpers.get_api_data(f"/pets/{pet_id}")
    assert verify_pet_response.status_code == 200
    updated_pet = verify_pet_response.json()
    assert_that(updated_pet['status'], is_("sold"))
