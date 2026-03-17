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
def test_order():
    payload = {
        "pet_id": 1,
        "quantity": 1,
        "status": "placed"
    }

    response = api_helpers.post_api_data("/store/order", payload)
    data = response.json()

    order_id = data.get("order_id") or data.get("id")

    return order_id

    # cleanup (optional)
    api_helpers.delete_api_data(f"/store/order/{order_id}")



@pytest.mark.parametrize("status", ["pending","sold","available"])
def test_patch_order_by_id(order_id, status):

    test_endpoint = f"/store/order/{order_id}"

    payload = {
        "status": status
    }
    response = api_helpers.patch_api_data(test_endpoint, payload)
    assert response.status_code == 200
    data = response.json()
    assert data.get("message") == "Order and pet status updated successfully"
    assert data.get("order_id") == test_order
