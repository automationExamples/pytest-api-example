import random
from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_

@pytest.mark.parametrize("status", ['available', 'sold', 'pending'])
def test_patch_order_by_id(status):
    pet_id = random.randint(30,25000)
    create_pet(pet_id)
    order_id = create_order(pet_id)
    order_status = {"status" : status}
    endpoint = f"/store/order/{order_id}"

    response = api_helpers.patch_api_data(endpoint, order_status)
    assert response.status_code == 200


def create_pet(id):
    pet ={'id': id, 'name': 'test_name', 'type': 'dog', 'status': 'available'}
    endpoint = "/pets/"

    response = api_helpers.post_api_data(endpoint, pet)

    assert response.status_code == 201

    validate(instance=response.json(), schema=schemas.pet)


def create_order(pet_id):
    create_endpoint = "/store/order"
    order = { 'id': None, 'pet_id': pet_id}
    response = api_helpers.post_api_data(create_endpoint,order)
    assert response.status_code == 201
    validate(instance=response.json(), schema=schemas.order)
    return response.json()['id']


def verify_order_status(pet_id, status):
    endpoint = f"/pets/{pet_id}"
    response = api_helpers.get_api_data(endpoint)
    assert response.status_code == 200
    assert response.json()["status"] == status   

        
