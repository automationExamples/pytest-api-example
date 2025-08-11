import random
from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_


def test_patch_order_by_id():

    #creating pet
    create_pet_endpoint = "/pets/"
    pet_id = random.randint(1,1000)
    pet = {
        'id': pet_id, 'name': 'testPet', 'type': 'dog', 'status': 'available'
    }
    pet_response = api_helpers.post_api_data(create_pet_endpoint,pet)
    assert pet_response.status_code == 201
    
    
    #creating an order
    create_endpoint = "/store/order"
    order = { 'id': None, 'pet_id': pet_id}
    order_response = api_helpers.post_api_data(create_endpoint,order)
    assert order_response.status_code == 201
    validate(instance=order_response.json(), schema=schemas.order)
    
    order_id = order_response.json()['id']

    #updating the order status
    endpoint = "/store/order/" + order_id
    order_status = {'status' : 'sold'}
    response = api_helpers.patch_api_data(endpoint,order_status)

    assert response.status_code == 200

    #verifing the status change
    test_endpoint = "/pets/"+ str(pet_id)

    pet_update_response = api_helpers.get_api_data(test_endpoint)

    assert pet_update_response.status_code == 200

    #updated status validation 
    assert pet_update_response.json()['status'] == 'sold'

    
