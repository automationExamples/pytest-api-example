# Pytest API Example - Test Report

## Executive Summary
Successfully completed testing implementation for the Petstore API project. All tests are now passing with comprehensive coverage for pet and store operations.

**Test Status:** ✅ 7/7 Passing

---

## Bugs Found and Fixed

### 1. Schema Validation Bug in `schemas.py`
**Severity:** High
**Impact:** Test failures on schema validation

**Issue:** The pet schema defined `"name"` field as type `"integer"` instead of `"string"`
```python
# BEFORE (Incorrect)
"name": {
    "type": "integer"
}

# AFTER (Fixed)
"name": {
    "type": "string"
}
```

**Why it matters:** Pet names like "snowball", "ranger", "flippy" are strings, not integers. This caused `test_pet_schema` to fail during validation.

---

### 2. Port Conflict with macOS AirPlay Receiver
**Severity:** Critical
**Impact:** All API tests returning 403 Forbidden errors

**Issue:** Port 5000 was blocked by macOS AirPlay Receiver, returning HTTP 403 errors instead of connecting to Flask

**Fix:** Changed Flask app and test configuration to use port 5001
- Updated `app.py` to run on port 5001
- Updated `api_helpers.py` base_url to `http://localhost:5001`

---

### 3. Test Data State Mutation in `test_store.py`
**Severity:** Medium
**Impact:** Tests pass once, fail on subsequent runs

**Issue:** The test fixture tried to create an order for pet_id 2 (flippy). After the first test run, that pet's status changed from "available" to "pending", making it unavailable for orders.

**Symptom:**
```
KeyError: 'id'  # Order creation failed, returned error message instead
```

**Root Cause:** The API modifies pet status when creating orders. Tests don't reset state between runs.

**Fix:** Made the fixture resilient by trying multiple pet IDs
```python
@pytest.fixture
def test_order():
    # Try pet_id 0 first (snowball - should be available)
    # If not available, try pet_id 2 (flippy)
    for pet_id in [0, 2]:
        order_data = {"pet_id": pet_id}
        response = api_helpers.post_api_data("/store/order", order_data)
        order = response.json()
        if 'id' in order:
            return order

    pytest.fail("No available pets to create an order")
```

---

### 4. Test Isolation Issue (Not Fixed - Design Limitation)
**Severity:** Medium
**Impact:** Tests depend on API state, causing flakiness

**Issue:** The in-memory API doesn't reset between test runs. Tests modify pet statuses and create orders, polluting state for subsequent runs.

**Current Workaround:** Fixture tries multiple pets to find an available one

**Recommended Solution for Production:**
- Add API endpoint to reset test data
- Use a separate test database with transactions/rollback
- Implement database fixtures in conftest.py

---

## Tests Implemented

### 1. `test_pet.py` - Pet Endpoints (6 tests)

#### `test_pet_schema`
- **Purpose:** Validate response schema against defined model
- **Status:** ✅ PASSING
- **What it tests:** GET `/pets/1` returns valid pet matching schema

#### `test_find_by_status_200` (Parameterized)
- **Purpose:** Find pets by status with comprehensive validation
- **Status:** ✅ PASSING (3 test cases)
- **Parameters:** `["available", "pending", "sold"]`
- **What it tests:**
  - Response code is 200
  - Response is a list
  - Each pet's status matches the filter parameter
  - Each pet validates against the pet schema

#### `test_get_by_id_404` (Parameterized)
- **Purpose:** Validate 404 error handling for non-existent pets
- **Status:** ✅ PASSING (2 test cases)
- **Parameters:** `[999, 100]`
- **What it tests:**
  - Response code is 404
  - Error message contains "not found"

### 2. `test_store.py` - Store Operations (1 test)

#### `test_patch_order_by_id`
- **Purpose:** Test PATCH endpoint for updating order status
- **Status:** ✅ PASSING
- **Fixture:** `test_order()` - Creates test order dynamically
- **What it tests:**
  - Successfully creates an order via fixture
  - PATCH request updates order status
  - Response code is 200
  - Success message validates correctly
  - Order validates against order schema

---

## Configuration Changes Made

### 1. `app.py`
```python
# Changed from:
app.run(debug=True)

# To:
app.run(debug=True, port=5001)
```

### 2. `api_helpers.py`
```python
# Changed from:
base_url = 'http://localhost:5000'

# To:
base_url = 'http://localhost:5001'
```

### 3. `schemas.py`
Added new Order schema:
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

## Test Results

```
============================= test session starts ==============================
test_pet.py::test_pet_schema PASSED                                      [ 14%]
test_pet.py::test_find_by_status_200[available] PASSED                   [ 28%]
test_pet.py::test_find_by_status_200[pending] PASSED                     [ 42%]
test_pet.py::test_find_by_status_200[sold] PASSED                        [ 57%]
test_pet.py::test_get_by_id_404[999] PASSED                              [ 71%]
test_pet.py::test_get_by_id_404[100] PASSED                              [ 85%]
test_store.py::test_patch_order_by_id PASSED                             [100%]

======================== 7 passed in 0.14s =========================
```

---

## How to Run Tests

### Run all tests
```bash
python3 -m pytest -v
```

### Run specific test file
```bash
python3 -m pytest test_pet.py -v
python3 -m pytest test_store.py -v
```

### Generate HTML report
```bash
python3 -m pytest -v --html=report.html --self-contained-html
```

### Run with detailed output
```bash
python3 -m pytest -v -s
```

---

## Dependencies Installed

- `requests` - HTTP library for API calls
- `pytest` - Testing framework
- `pyhamcrest` - Matcher library for assertions
- `jsonschema` - Schema validation
- `pytest-html` - HTML report generation
- `flask_restx` - REST API framework
- `flask` - Web framework

---

## Project Structure

```
pytest-api-example/
├── app.py                 # Flask REST API
├── api_helpers.py         # API request helpers
├── schemas.py             # JSON schemas for validation
├── test_pet.py            # Pet endpoint tests (6 tests)
├── test_store.py          # Store endpoint tests (1 test)
└── README.md              # Project documentation
```

---

## API Endpoints Tested

### Pets
- `GET /pets/` - List all pets
- `GET /pets/{pet_id}` - Get pet by ID
- `GET /pets/findByStatus?status={status}` - Find pets by status

### Store
- `POST /store/order` - Create an order
- `PATCH /store/order/{order_id}` - Update order status

---

## Recommendations

### Short Term
1. ✅ All tests are passing
2. Run tests after each code change
3. Generate HTML reports for CI/CD pipeline

### Medium Term
1. Implement test data reset endpoint in API
2. Add conftest.py with database fixtures
3. Add more edge case tests
4. Test invalid input validation

### Long Term
1. Use persistent database instead of in-memory storage
2. Implement proper database transactions
3. Add integration tests with multiple scenarios
4. Set up CI/CD pipeline with automated test runs

---

## Notes

- Tests are designed to validate both happy paths and error cases
- Schema validation ensures API responses match contract
- Parameterized tests reduce code duplication
- Pytest fixtures provide clean test data setup
- All tests use assertions and hamcrest matchers for flexible validation
