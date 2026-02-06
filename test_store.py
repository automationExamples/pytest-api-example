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
# Create unique test data
@pytest.fixture(scope='module')
def create_pet():
    # Get new unknown pet id value
    list_all_pets_endpoint = '/pets/'
    response = api_helpers.get_api_data(list_all_pets_endpoint)
    assert response.status_code == 200
    all_pets_response = response.json()
    pet_id = int(all_pets_response[-1]["id"]) + 1

    # Create new pet data
    new_pet_name = 'Test Pet'
    new_pet_type = 'fish'
    new_pet_status = 'available'
    new_pet_data = {
        "id": int(pet_id),
        "name": new_pet_name,
        "type": new_pet_type,
        "status": new_pet_status
    }
    create_pet_endpoint = '/pets/'
    response = api_helpers.post_api_data(create_pet_endpoint, new_pet_data)
    assert response.status_code == 201
    new_pet = response.json()
    try:
        validate(instance=new_pet, schema=schemas.pet)
    except Exception as e:
        assert_that(True, is_(False), f'Schema Validation error {e}')
    
    yield new_pet

    # teardown test pet data
    delete_endpoint = f'/pets/{pet_id}'
    api_helpers.delete_api_data(delete_endpoint)


# Create test order
@pytest.fixture(scope='module')
def create_pet_order(create_pet):
    fixture_endpoint = '/store/order'

    pet_id = create_pet["id"]
    new_order_payload = {"pet_id": pet_id}
    response = api_helpers.post_api_data(fixture_endpoint, new_order_payload)
    res_status_code = response.status_code

    assert_that(res_status_code, is_(201), f'Failed to create pet order')

    new_order = response.json()
    test_schema = schemas.order

    assert_that(new_order["pet_id"], is_(pet_id), f'Pet ID {pet_id} differs from update')

    try:
        validate(instance=new_order, schema=test_schema)
    except Exception as e:
        assert_that(True, is_(False), f'Schema Validation error {e}')

    # return new_order
    yield new_order

    # teardown test order data
    delete_endpoint = f'/store/order/{new_order["id"]}'
    api_helpers.delete_api_data(delete_endpoint)


def test_patch_order_by_id(create_pet_order):
    pet_id = str(create_pet_order["id"])
    patch_endpoint = f'/store/order/{pet_id}'
    new_status = 'pending'
    order_payload = {"status": new_status}

    response = api_helpers.patch_api_data(patch_endpoint, order_payload)
    res_status_code = 200

    assert_that(res_status_code, is_(200), f'Failed Patch response')

    test_order = response.json()

    # Validate the response message "Order and pet status updated successfully"
    response_message = 'Order and pet status updated successfully'
    assert_that(
        test_order["message"], 
        contains_string(response_message),
        f'Order update status "{new_status}" unsuccessful for pet id: {pet_id}'
    )

    # check pet has been updated and still valid
    get_pet_endpoint = f'/pets/{create_pet_order["pet_id"]}'
    response = api_helpers.get_api_data(get_pet_endpoint)
    res_status_code = 200
    assert_that(res_status_code, is_(200), f'Failed Pet response {response.json()}')
    test_pet = response.json()
    test_pet_schema = schemas.pet
    try:
        validate(instance=test_pet, schema=test_pet_schema)
    except Exception as e:
        assert_that(True, is_(False), f'Schema Validation error {e}')
    assert_that(
        test_pet["status"], 
        contains_string(new_status), 
        f'Unexpected status for pet: {test_pet}'
    )