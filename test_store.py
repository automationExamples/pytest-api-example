from jsonschema import validate
import pytest
import random
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message 'Order and pet status updated successfully'
'''
@pytest.fixture
def create_order():
    'Create a random order for an available pet.'
    response = api_helpers.get_api_data('/pets/findByStatus', params={'status': 'available'})
    assert_that(response.status_code, is_(200))
    available_pets = response.json()

    if not available_pets:
        raise Exception('No pets available to order!')

    pet = random.choice(available_pets)
    pet_id = pet['id']


    create_order_data = {'pet_id': pet_id}
    post_endpoint = '/store/order'
    response = api_helpers.post_api_data(post_endpoint, create_order_data)
    print('POST response:', response.text, response.status_code)
    assert response.status_code == 201, f'Failed to create order: {response.text}'


    return response.json()


def test_patch_order_by_id(create_order):
    order_id = create_order['id']
    '''Patch order'''
    patch_endpoint = f'/store/order/{order_id}'
    patch_params = {'status': 'sold'}
    response = api_helpers.patch_api_data(patch_endpoint, patch_params)
    print('PATCH response:', response.text, response.status_code)
    '''Validate response code and message'''
    assert_that(response.status_code, is_(200))
    assert_that(response.text, contains_string('Order and pet status updated successfully'))

    '''Validate schema'''
    response_json = response.json()
    validate(instance=response_json, schema=schemas.order_update_response)
