from jsonschema import validate
import pytest
import schemas
import api_helpers
import uuid
import random
from app import PET_TYPE
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

@pytest.fixture()
def create_pet():
    endpoint = "/pets/"
    params = {
        "id" : uuid.uuid4().int,
        "name" : str(uuid.uuid4())[:6],
        "type": random.choice(PET_TYPE),
        "status": "available"
    }

    response = api_helpers.post_api_data(endpoint, params)
    pet = response.json()
    return pet

@pytest.fixture
def create_order(create_pet):
    # Create a new order to be used in the test
    endpoint = "/store/order"
    request_body = {
        "pet_id": create_pet["id"],
    }

    response = api_helpers.post_api_data(endpoint, request_body)
    validate(instance=response.json(), schema=schemas.order)
    return response.json()


@pytest.mark.parametrize("status", ['available', 'sold'])
def test_patch_order_by_id(status, create_order):
    endpoint = f"/store/order/{create_order["id"]}"
    request_body = {
        "status": status
    }

    response = api_helpers.patch_api_data(endpoint, request_body)
    print(response.json())

    assert_that(response.status_code, is_(200))
    assert_that(response.json().get("message"), is_("Order and pet status updated successfully"))