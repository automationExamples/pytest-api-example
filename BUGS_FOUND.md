# Bugs Found

## Pet schema mismatch
- File: `schemas.py`
- Issue: `pet.name` was typed as `integer` in the JSON schema.
- Actual API response: `name` is a string.
- Fix: updated schema to `name` type `string`.