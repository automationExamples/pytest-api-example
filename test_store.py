from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.fixture
def available_pet():
    """Fixture to find and return an available pet for order tests"""
    pets_resp = api_helpers.get_api_data('/pets/')
    assert pets_resp.status_code == 200, f"Expected 200 listing pets, got {pets_resp.status_code}"
    pets_list = pets_resp.json()
    pet = next((p for p in pets_list if p.get('status') == 'available'), None)
    if pet is None:
        pytest.skip('No available pet to create an order for')
    return pet

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id(available_pet):
    pet_id = available_pet.get('id')

    # Place a new order for the available pet
    post_endpoint = '/store/order'
    post_data = {'pet_id': pet_id}
    post_resp = api_helpers.post_api_data(post_endpoint, post_data)
    assert post_resp.status_code == 201, f"Expected 201 creating order, got {post_resp.status_code}"
    order = post_resp.json()
    order_id = order.get('id')
    assert order_id, 'Order ID missing in create response'
    
    # Validate order schema
    try:
        validate(instance=order, schema=schemas.order)
    except Exception as e:
        pytest.fail(f"Order schema validation failed: {e}")

    # Update the order status to 'sold'
    patch_endpoint = f"/store/order/{order_id}"
    patch_data = {'status': 'sold'}
    patch_resp = api_helpers.patch_api_data(patch_endpoint, patch_data)
    assert patch_resp.status_code == 200, f"Expected 200 patching order, got {patch_resp.status_code}"
    resp_json = patch_resp.json()
    assert resp_json.get('message') == 'Order and pet status updated successfully'

    # Verify the pet's status was updated
    pet_resp = api_helpers.get_api_data(f'/pets/{pet_id}')
    assert pet_resp.status_code == 200, f"Expected 200 getting pet, got {pet_resp.status_code}"
    pet = pet_resp.json()
    assert pet.get('status') == 'sold', f"Expected pet status 'sold', got '{pet.get('status')}'"

    # Cleanup: set order/pet back to available so tests are idempotent
    cleanup_resp = api_helpers.patch_api_data(patch_endpoint, {'status': 'available'})
    assert cleanup_resp.status_code == 200, f"Expected 200 during cleanup, got {cleanup_resp.status_code}"
