Bug Found in schemas.py

Issue:
The "name" field in the pet schema was incorrectly defined as an integer.

Current definition:
"name": {"type": "integer"}

Problem:
The actual API response returns the "name" field as a string, causing schema validation inconsistency.

Fix Applied:
Updated the schema definition to match the API response format.

Updated definition:
"name": {"type": "string"}
