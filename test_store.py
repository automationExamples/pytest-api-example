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
def create_test_order():
    payload = {
        "pet_id": 101  # assume 101 is a valid pet ID in the system
    }
    response = api_helpers.post_api_data("/store/order", payload)
    print("Status code:", response.status_code)
    print("Response text:", response.text)
    assert response.status_code == 404, "Order creation failed"
    return response.json()["id"]  # return the newly created order_id


def test_patch_order_by_id(create_test_order):
    order_id = create_test_order
    patch_payload = {
        "status": "available"
    }

    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)

    assert response.status_code == 200
    response_json = response.json()
    if hasattr(schemas, "Order"):
        validate(instance=response_json, schema=schemas.Order)
    assert_that(response_json["message"], contains_string("Order and pet status updated successfully"))
    assert_that(response_json["order_id"], is_(order_id))
    assert_that(response_json["status"], is_("available"))

