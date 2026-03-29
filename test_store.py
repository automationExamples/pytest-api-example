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
def order_id():
    """Create an order for an available pet and return the order ID."""
    response = api_helpers.post_api_data("/store/order", {"pet_id": 0})
    assert response.status_code == 201
    validate(instance=response.json(), schema=schemas.order)
    return response.json()["id"]

def test_patch_order_by_id(order_id):
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", {"status": "sold"})

    assert response.status_code == 200
    assert_that(response.json()["message"], is_("Order and pet status updated successfully"))
