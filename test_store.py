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
def created_order():
    for pet_id in (0, 2):
        response = api_helpers.post_api_data("/store/order", {"pet_id": pet_id})
        if response.status_code == 201:
            order = response.json()
            validate(instance=order, schema=schemas.order)
            yield order
            return
    pytest.fail("no available pet")


def test_patch_order_by_id(created_order):
    order_id = created_order["id"]
    test_endpoint = f"/store/order/{order_id}"
    patch_data = {"status": "sold"}

    response = api_helpers.patch_api_data(test_endpoint, patch_data)

    assert response.status_code == 200
    data = response.json()
    validate(instance=data, schema=schemas.order_update_response)
    assert_that(data["message"], is_("order and pet status updated"))
