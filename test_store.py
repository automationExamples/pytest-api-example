from urllib import response

from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
import json
import uuid

'''
TODO: Finish this test by...
1) Creat/ing a function to test the PATCH request /storeorder/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''


@pytest.fixture
def create_pet():
    pet_data = {
        "id": uuid.uuid4().int % 1000000,
        "name": "Test Pet",
        "type": "dog",
        "status": "available"
    }
    response = api_helpers.post_api_data("/pets", pet_data)
    assert response.status_code == 201
    created_pet = response.json()
    print("\nCreated Pet JSON:")
    print(json.dumps(created_pet, indent=4))
    yield created_pet


@pytest.fixture
def create_order(create_pet):
    pet_data = {"id": create_pet["id"],
                "name": "Test Pet", "type": "dog", "status": "available"}
    api_helpers.post_api_data("/pets", pet_data)
    order_data = {
        "pet_id": create_pet["id"]}
    response = api_helpers.post_api_data("/store/order", data=order_data)
    assert response.status_code == 201
    created_order = response.json()
    print("\nCreated Order JSON:")
    print(json.dumps(created_order, indent=4))
    yield created_order  # provide it to the test
    # validating schema after test run to ensure it is correct even if the test fails before this point
    validate(instance=created_order, schema=schemas.order)


def test_patch_order_by_id(create_order):
    order_id = create_order["id"]
    test_endpoint = f"/store/order/{order_id}"

    data = {
        "status": "sold"
    }

    response = api_helpers.patch_api_data(test_endpoint, data)

# Validate status code
    assert response.status_code == 200

    response_json = response.json()
    print(json.dumps(response_json, indent=4))

# Validate response message
    assert_that(
        response_json["message"],
        contains_string("Order and pet status updated successfully"))
