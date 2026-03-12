# Test Notes

## Approach
The tests were completed with the smallest practical changes and were written to validate real API behavior rather than only checking status codes. Where possible, the tests use the existing seeded API data instead of modifying helpers or introducing new abstractions.

## Avoiding brittle test data
Hardcoded pet IDs were avoided for positive-path validation. The pet schema test first retrieves the current pet collection and then reuses a returned ID for the detailed lookup. This keeps the test resilient if seeded IDs change across environments.

## Schema validation
Responses are validated against the shared JSON schema so the tests verify structure and field types in addition to HTTP status. The schema was corrected to match the actual API contract returned by the application.

## Verifying API behavior
The status filter test checks that every returned object both matches schema and has the requested `status` value. The PATCH order test creates a real order from an available pet, updates it, asserts the success message, and then performs a follow-up GET on the related pet to confirm the observable state change.

## Deterministic design
Negative-path coverage uses clearly invalid IDs for stable 404 validation. The store PATCH flow starts from `/pets/findByStatus?status=available` so it creates its own valid prerequisite data path instead of assuming a specific pet or order already exists.

## Known issues
Discovered issues and starter-test inconsistencies are documented in `BUG_REPORT.md`.
