# Sample API Test Using Pytest and SwaggerUI

## System Requirements

python 3.x.x


## Setup

* Install Visual Studio Code (or any editor)

https://code.visualstudio.com/download


* Install Python 3.x.x (latest)

https://www.python.org/downloads/

* Create a project in vscode, open the terminal

```bash
git clone https://github.com/automationExamples/pytest-api-example.git
pip install requests pytest pyhamcrest jsonschema pytest-html flask_restx flask
```

### Recommended vscode extensions

Python, Pylance, autopep8


## Instructions
* You'll need to open two terminal instances, one for the local server, one to run pytest
```bash
python app.py
```
* Once it is running, you can access the SwaggerUI in a browser via http://localhost:5000 OR http://127.0.0.1:5000
* To run the test, use the following command. When the tests complete, a 'report.html' is generated
```bash
pytest -v --html=report.html
```
* It is not expected that you complete every task, however, please give your best effort 
* You will be scored based on your ability to complete the following tasks:

- [ ] Install and setup this repository on your personal computer
- [ ] Complete the automation tasks listed below

### Tasks
- [ ] Extend and fix the 3 tests from [test_pet.py](test_pet.py#1). There are TODO instructions for each test listed in the file
- [ ] Create the PATCH test for [test_store.py](test_store.py#1). There are TODO instructions for test along with optional tasks
- [ ] Take note of any bugs you may have found

Bugs Found in the current implementation:
1. Incorrect data type in the pet schema definition(schemas.py, line 9)
The name field in the pet schema was incorrectly typed as "integer" when it should be "string".
Since pet names like "snowball" and "ranger" are text values, this caused the JSON schema validation in test_pet_schema to fail consistently. 

2. Missing f-string prefix on error message(app.py, line 101)
The error message for invalid pet status was written as a plain string 'Invalid pet status {status}' instead of an f-string. As a result, the literal text {status} was being returned to the client rather than the actual status value provided in the request.

3. No input validation on PATCH request body(app.py, line 154)
The order update endpoint directly accessed update_data['status'] without first checking whether the field existed in the request body.If a client sends a PATCH request without a status field, this causes an unhandled KeyError crash instead of returning a clean 400 Bad Request response.

4. Incomplete parameterization in status filter test(test_pet.py, line 29)
The test_find_by_status_200 test was only parametrized with "available", leaving "sold" and "pending" completely untested. All three statuses defined in the application should be covered to ensure the filter endpoint behaves correctly across all valid inputs.

5. Wrong string in 404 assertion (test_pet.py, line 54)
The assertion was checking for "not_found" with an underscore, while the actual API error message returns "not found" with a space. This mismatch meant the assertion would never pass regardless of the response.

6. Invalid edge case in 404 test and unimplemented test body(test_pet.py, line 49)
The test_get_by_id_404 test included -1 as a parametrized value, but Flask's<int:pet_id> URL converter only matches positive integers. Negative values are rejected at the routing level before reaching the application logic, resulting in an unexpected response format that does not match the assertion. The test body was also left unimplemented with just pass.
