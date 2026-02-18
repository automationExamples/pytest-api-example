# Bug Report

# Issues Found and Fixed

### 1. ** Schema Type Mismatch in `schemas.py`**
 The `name` field in the pet schema was defined as `"type": "integer"` but should be `"type": "string"`
```python
# BEFORE (WRONG):
"name": {
    "type": "integer"
}

# AFTER (FIXED):
"name": {
    "type": "string"
}
```

---

### 2. ** Missing Order Schema in `schemas.py`**
 No schema was defined for order objects, making it impossible to validate order responses
**Solution:** Added a new `order` schema that validates order structure:
```python
order = {
    "type": "object",
    "required": ["id", "pet_id"],
    "properties": {
        "id": {"type": "string"},
        "pet_id": {"type": "integer"},
        "status": {
            "type": "string",
            "enum": ["available", "sold", "pending"]
        }
    }
}
```

---

### 3. ** Test Code Organization in `test_store.py`**
Test logic was tightly coupled (finding pets inline in test), making it hard to reuse across multiple order tests
Created a reusable pytest fixture `available_pet()` that:
- Fetches available pets
- Skips test gracefully if none available
- Can be reused in multiple test functions

---
