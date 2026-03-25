# Bug Report Summary

---

## BUG 1: Schema mismatch for `name` field

**Title:**  
Schema validation failure due to incorrect data type for `name` field  

**Module / Location:**  
Pet API – `/pets/{pet_id}`  
File: `schemas.py`  

**Description:**  
While validating the API response for `/pets/{pet_id}`, it was observed that the `name` field is defined as an integer in the schema, whereas the API returns it as a string (e.g., `"ranger"`). This mismatch causes schema validation to fail even though the API response is correct.

**Expected Result:**  
The schema should define `name` as a string and validation should pass  

**Actual Result:**  
Schema expects integer → validation fails  

**Impact:**  
High – causes false negatives in automation tests  

**Severity / Priority:**  
Severity: High  
Priority: High  

**Suggested Fix:**  
```python
"name": {
    "type": "string"
}
```

---

## BUG 2: PATCH API does not return updated resource

**Title:**  
PATCH endpoint does not return updated order or pet details  

**Module / Location:**  
Store API – `/store/order/{order_id}`  

**Description:**  
PATCH endpoint only returns a success message and does not include updated data, making validation difficult.

**Expected Result:**  
Response should include updated order or pet details  

**Actual Result:**  
```json
{ "message": "Order and pet status updated successfully" }
```

**Impact:**  
Medium – limits validation capability  

---

## BUG 3: Inconsistent error response format

**Title:**  
API returns inconsistent error response formats  

**Description:**  
Some error responses return JSON, while others return HTML (Flask default), causing parsing issues.

**Expected Result:**  
Consistent JSON error response  

**Actual Result:**  
Mixed formats  

**Impact:**  
Medium – causes JSON parsing failures  

---

## BUG 4: Invalid ID types not handled properly

**Title:**  
Invalid data types for `pet_id` are not handled consistently  

**Description:**  
Non-integer inputs like `"abc"` or `None` do not reach API logic and return framework-level HTML responses.

**Expected Result:**  
Return proper JSON error  

**Actual Result:**  
Returns HTML error page  

**Impact:**  
Medium – inconsistent API behavior  

---