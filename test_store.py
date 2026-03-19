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


@pytest.mark.parametrize("order_id, status", [(1,"available")])
# TODO...
def test_patch_order_by_id(order_id, status):
    test_endpoint = f"/store/order/{order_id}"
    data = {
        "status": status
    }

    response = api_helpers.patch_api_data(test_endpoint,data)
    print(f"Response: {response.content}")
    
    assert response.status_code == 200
    validate(instance=response.json(), schema=schemas.order)
    assert_that(response.text, contains_string("Order and pet status updated successfully"))
    



