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

'''
STEPS:
-1) Crete a URL for PATCH request /store/order/{order_id}
2) Perapare the request body for PATCH request which accepts the below as defined in Swagger alond with what order id to pacth for as 
part of query param.
{
  "status": "available"
}
3.Then we will call this function "patch_api_data(endpoint, data):" to send the request 
4.After that we can check the HTTP status code and verify the response message.

'''
def test_patch_order_by_id():
    pass
