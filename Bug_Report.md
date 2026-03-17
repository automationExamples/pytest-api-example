API Testing Findings

1. Schema Mismatch

schemas.py defines the "name" field as integer:

"name": {"type": "integer"}

However the API returns:

{
"id": 1,
"name": "ranger",
"type": "dog",
"status": "pending"
}

This causes schema validation failure.

Since instructions specify not modifying provided files,
the tests capture this issue using pytest.xfail.


2. Status Validation

The endpoint /pets/findByStatus returns:

400 Bad Request

for:

- invalid status
- empty status
- numeric status
- missing status parameter


3. Edge Cases Covered

Pets API

- valid statuses
- invalid statuses
- missing query parameter
- negative pet id
- large pet id
- pet id = 0

Store API

- PATCH order update
- invalid order ids
- empty PATCH payload
- malformed PATCH payload


4. PATCH Endpoint Limitation

PATCH /store/order/{order_id} returns 404 because
orders cannot be created beforehand.

POST /store/order also returns 404.

Therefore PATCH cannot be fully validated and tests
mark this behavior as expected failure.
