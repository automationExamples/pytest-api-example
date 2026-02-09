import pytest
import api_helpers
from hamcrest import assert_that, is_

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
    # create a fresh pet so we have something available to order
    pet_payload = {"id": 50, "name": "buddy", "type": "dog", "status": "available"}
    resp = api_helpers.post_api_data("/pets/", pet_payload)
    assert resp.status_code == 201

    # place an order for that pet
    order_payload = {"pet_id": 50}
    resp = api_helpers.post_api_data("/store/order", order_payload)
    assert resp.status_code == 201

    return resp.json()["id"]


def test_patch_order_by_id(order_id):
    patch_payload = {"status": "sold"}
    response = api_helpers.patch_api_data(f"/store/order/{order_id}", patch_payload)

    assert response.status_code == 200
    body = response.json()
    assert_that(body["message"], is_("Order and pet status updated successfully"))
