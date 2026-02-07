# Pytest API Example -- Automated Testing & Bug Findings

This project contains automated API tests written in **Python + pytest**
for a sample **Pet Store / Order** REST API. The goal of the project is
to validate API behavior, response schemas, and uncover functional and
specification defects through automated testing.

------------------------------------------------------------------------

## 🧪 Tech Stack

-   Python 3.11
-   pytest
-   requests
-   jsonschema
-   PyHamcrest
-   pytest-html

------------------------------------------------------------------------

## 📁 Project Structure

    pytest-api-example/
    ├── api_helpers.py
    ├── schemas.py
    ├── test_pet.py
    ├── test_store.py
    ├── api_bug_report.csv
    └── README.md

------------------------------------------------------------------------

## ▶️ How to Run the Tests

``` bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python -m pytest -v
```

------------------------------------------------------------------------

## ✅ Test Coverage

### Pet Endpoints

-   GET /pets/{id}
-   GET /pets/findByStatus
-   Schema validation
-   Edge-case validation

### Store / Order Endpoints

-   POST /store/order
-   PATCH /store/order/{order_id}

------------------------------------------------------------------------

## 🔍 How Bugs Were Discovered

Bugs were discovered using automated testing as a diagnostic tool rather
than only validating happy paths.

### 1. Schema Validation

Schema mismatches exposed spec drift between Swagger and actual API
responses.

### 2. Parameterized Tests

Parameterized tests revealed undocumented behavior and edge cases.

### 3. Fixture-Based Setup

Dynamic data creation uncovered undocumented business rules.

### 4. Negative Testing

Invalid inputs exposed incorrect HTTP status codes.

### 5. Transport-Level Validation

Strict JSON content-type enforcement was discovered via request
failures.

### 6. Failure-Driven Debugging

Test failures were analyzed to distinguish incorrect assumptions from
real defects.

------------------------------------------------------------------------

## 🐞 Bugs & Issues Found

See **api_bug_report.csv** for a full Jira-ready defect list.

------------------------------------------------------------------------

## 🚀 Future Improvements

-   CI integration
-   Expanded negative tests
-   Error schema validation

------------------------------------------------------------------------

## ✍️ Author Notes - Aisha M Shiddat

This project demonstrates real-world API testing, schema validation, and
defect discovery.
