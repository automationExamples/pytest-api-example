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
@pytest.fixture
def create_order():
    # Find an available pet
    response = api_helpers.get_api_data("/pets/findByStatus", {"status": "available"})
    pets = response.json()
    assert pets, "No available pets to order."
    pet = pets[0]
    # Place an order for the pet
    order_data = {"pet_id": pet["id"]}
    response = api_helpers.post_api_data("/store/order", order_data)
    assert response.status_code == 201
    order = response.json()
    return order

def test_patch_order_by_id(create_order):
    order = create_order
    order_id = order["id"]
    patch_data = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_data)
    assert response.status_code == 200
    resp_json = response.json()
    assert resp_json["message"] == "Order and pet status updated successfully"
    # Optionally, check the order status was updated (if API returns updated order)
    # Validate order schema if needed

