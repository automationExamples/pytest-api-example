Petstore API – Bug Notes

1. Incorrect Error Message Formatting
Endpoint: GET /pets/findByStatus

Issue:
The error message uses a string instead of formatted string.

Code:
api.abort(400, 'Invalid pet status {status}')

Result:
Response returns literal text:
"Invalid pet status {status}"

Expected:
Should return:
"Invalid pet status <actual_status>"

Suggested Fix:
api.abort(400, f'Invalid pet status {status}')


2. Missing Validation in PATCH /store/order/{order_id}

Issue:
If request body does not include "status", API may throw an exception.

Code:
order['status'] = update_data['status']

Expected:
API should validate input and return 400 Bad Request.


3. Pet Creation Allows Null Type

Endpoint: POST /pets/

Issue:
If "type" is not provided, response returns:

"type": null

Expected:
"type" should be mandatory according to model definition.