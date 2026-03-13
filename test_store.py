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
def test_patch_order_by_id():
    pass
    # 1) Place an order for an available pet (pick pet id 0 from app.py initial data)
    pet_id = 0
    post_resp = api_helpers.post_api_data('/store/order', {'pet_id': pet_id})
    assert post_resp.status_code == 201
    order = post_resp.json()
    order_id = order.get('id')
    assert order_id is not None

    # 2) Patch the order to change status to 'sold'
    patch_resp = api_helpers.patch_api_data(f'/store/order/{order_id}', {'status': 'sold'})
    # The API returns 200 with a message on success
    assert patch_resp.status_code == 200
    assert patch_resp.json().get('message') == 'Order and pet status updated successfully'

    # 3) Verify the pet status has been updated to 'sold'
    pet_resp = api_helpers.get_api_data(f'/pets/{pet_id}')
    assert pet_resp.status_code == 200
    pet = pet_resp.json()
    assert pet.get('status') == 'sold'
    validate(instance=pet, schema=schemas.pet)
