# Identified Defects – API Automation Assessment

This document lists defects identified during automated API testing using
pytest, Swagger-based contract analysis, and JSON schema validation.
The goal is to document observed system behavior, assess risk, and explain
how automation was adapted without masking defects.

---

## BUG-01: POST /pets returns HTTP 500 for valid request payload

**Endpoint**  
POST /pets

**Severity**  
High

**Description**  
Creating a pet with a valid request payload intermittently returns an
HTTP 500 Internal Server Error. The request payload conforms to the expected
API contract and contains no invalid or missing fields.

**Request Payload**
```json
{
  "name": "SchemaDog",
  "type": "dog",
  "status": "available"
}


Expected Result

HTTP 200 OK

Response contains the created pet object with a generated id

Actual Result

HTTP 500 Internal Server Error

Impact / Risk

Prevents reliable test data creation

Blocks schema/contract validation tests

Reduces confidence in API stability

Can break client workflows and CI/CD pipelines

Test Handling

The schema validation test dependent on pet creation is intentionally skipped
using pytest.skip

Skip reason is explicitly documented to avoid hiding the defect

Recommendation

Investigate backend error handling for POST /pets

Improve validation and error logging

Re-enable skipped tests once fixed

BUG-02: GET /pets/0 returns HTTP 200 instead of HTTP 404

Endpoint
GET /pets/{pet_id}

Severity
Medium

Description
Requesting a pet with ID 0 returns HTTP 200 OK, even though the resource
does not represent a valid or existing entity. Other invalid IDs correctly
return HTTP 404.

Steps to Reproduce

Send GET /pets/0

Expected Result

HTTP 404 Not Found

Actual Result

HTTP 200 OK

Impact / Risk

Inconsistent handling of invalid IDs

Violates RESTful API design expectations

Client applications may incorrectly assume ID 0 is valid

Negative test scenarios become unreliable

Test Handling

ID 0 is excluded from parameterized 404-negative tests

A dedicated test documents the current behavior explicitly

Recommendation

Treat ID 0 as invalid input

Return HTTP 404 or HTTP 400 consistently for invalid IDs

Summary

Defects were identified through shift-left, contract-first testing.
Automation reflects current system behavior while clearly documenting gaps.
Tests were not forced to pass, ensuring transparency and reducing production risk.