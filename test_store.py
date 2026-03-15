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

@pytest.mark.parametrize("pet_id", [("0"), ("1"), ("2")])
def test_order_schema(pet_id):
    test_endpoint = f"/store/order/{pet_id}"

    response = api_helpers.get_api_data(test_endpoint)

    assert response.status_code == 200
    print(response.json())

    # Validate the response schema against the defined schema in schemas.py
    validate(instance=response.json(), schema=schemas.pet)


@pytest.mark.parametrize("order_id, status", [("1","available")])
# TODO...
def test_patch_order_by_id(order_id, status):
    test_endpoint = f"/store/order/{order_id}"
    data = {
        "status": status
    }

    response = api_helpers.patch_api_data(test_endpoint,data)
    print(response)
    
    assert response.status_code == 200

