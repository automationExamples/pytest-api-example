1. Pet Schema Field Type Mismatch
•	In schemas.py, the pet.name property was defined with type integer.
•	The API response for /pets/{id} returns name as a string.
•	This caused schema validation to fail in the schema test.
•	The schema definition was updated to use type: string to match the actual API response.

2. Store Order PATCH Endpoint Behavior
•	PATCH /store/order/{order_id} returns 404 when the order does not exist.
•	No working create-order endpoint was available in this API implementation to create an order before patching.
•	Because of this, the PATCH test validates the current 404 behavior and response body instead of a successful update path.

3. Pet ID Edge Case Behavior
•	Pet ID 0 returns 200 instead of 404 in the current dataset.
•	Negative test cases were adjusted to use confirmed non-existent IDs (for example 4 and -1) to properly validate 404 behavior.
