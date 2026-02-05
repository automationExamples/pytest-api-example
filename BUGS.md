# Bugs Identified During Testing

This document lists issues identified while completing the pytest API automation assessment.  
All bugs were discovered through Swagger UI exploration and automated pytest execution.

---

## Bug 1: Pet can be created directly with status `sold`

**Endpoint:**  
POST `/pets`

**Steps to Reproduce:**
1. Send a POST request to `/pets` with the following payload:
   ```json
   {
    "id": 10,
    "name": "shelly",
    "type": "cat",
    "status": "sold"
    }
   ```
2. Observe the API response.

**Actual Result:**  
Pet is successfully created with status `sold`.

**Expected Result:**  
Pet creation should restrict initial status to valid pre-sale states (e.g., `available` or `pending`). `sold` status should only be set through the order workflow (POST `/store/order` followed by PATCH).

**Impact:**  
- Allows bypassing the intended business workflow.  
- Leads to invalid or inconsistent pet lifecycle states.

---

## Bug 2: Pet can be created with invalid type `rabbit`

**Endpoint:**  
POST `/pets`

**Steps to Reproduce:**
1. Send a POST request to `/pets` with the following payload:
   ```json
   {
    "id": 11,
    "name": "kelly",
    "type": "rabbit",
    "status": "available"
    }
   ```
2. Observe the API response.

**Actual Result:**  
Pet is successfully created with type `rabbit`.

**Expected Result:**  
Pet `type` should be restricted to allowed values only (`cat`, `dog`, `fish`) as defined in the API model/schema.

**Impact:**  
- Data integrity issue: pets are created with unsupported types.  
- Client applications relying on documented enums may break or behave unexpectedly.

---

## Bug 3: Incorrect error message for negative id  in `/pets/{pet_id}`

**Endpoint:**  
GET `/pets/-1`

**Steps to Reproduce:**
1. Call:
   ```
   GET /pets/-1
   ```

**Actual Result:**  
API returns an error response with html response like below:
```json
<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```

**Expected Result:**  
Error message should be descriptive with status 400, for example:
```json
{
  "message": "Invalid input"
}
```

**Root Cause (Likely):**  
The route is defined using a strict integer path converter (/pets/<int:pet_id>).

Negative values (-1) do not match the route and are rejected at the routing layer before reaching application-level validation.

As a result, Flask returns a default HTML 404 response instead of a structured JSON error.

**Impact:**  
- Inconsistent error format (HTML vs JSON) breaks API contract expectations.

- API consumers cannot reliably parse error responses.

- Client-side error handling and automation tests become more complex and brittle.

---

## Bug 4: Excessive and internal routing information exposed in 404 response for `/pets/{pet_id}`

**Endpoint:**  
GET `/pets/{pet_id}`

**Steps to Reproduce:**
1. Call:
   ```
   GET /pets/7
   ```

**Actual Result:**  
API returns an error response with html response like below:
```json
{
    "message": "Pet with ID 7 not found. You have requested this URI [/pets/7] but did you mean /pets/<int:pet_id> ?"
}
```

**Expected Result:**  
Error response should be concise and free of internal routing details, for example:
```json
{
  "message": "Pet with ID 7 not found"
}
```

**Root Cause (Likely):**  
Flask-RESTX automatically appends route suggestion/debug information to error messages generated via api.abort.

These framework-level hints are not being suppressed or overridden for external API responses.

**Impact:**  
- Leaks internal route structure and implementation details.

- Produces verbose and inconsistent error messages.

- Makes client-side error parsing and automation validation more brittle.

---

## Bug 5: Invalid `X-Fields` header returns empty successful response for `/pets/{pet_id}`

**Endpoint:**  
GET `/pets/{pet_id}`

**Headers:**  
'X-Fields: 1'

**Steps to Reproduce:**
1. Call:
   ```
   GET /pets/7
   ```

**Actual Result:**  
A- API returns HTTP 200
- Response body is an empty JSON object:
```json
{}
```

**Expected Result:**  
Error response should be concise and free of internal routing details, for example:
```json
{
  "message": "Invalid X-Fields value"
}
```

**Root Cause (Likely):**  
Flask-RESTX applies field masking without validating requested fields.

When no valid fields match the mask, all fields are filtered out, resulting in an empty response.

The application does not override or validate this behavior.

**Impact:**  
- Silent data loss with no indication of client error.

- Misleading successful responses.

- Client applications and automation may behave incorrectly due to empty payloads.

---

## Notes

- No application logic was modified unless explicitly required by the assessment.  
- Bugs were documented only, not fixed, to avoid altering application behavior beyond test requirements.

