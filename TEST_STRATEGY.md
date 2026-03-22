# Test Strategy

## Required test layers

### 1. Unit tests
Use for:
- mapping suggestion helpers
- canonical normalization transforms
- validation rule evaluation
- reconciliation calculations
- approval and period-close state guards

### 2. Integration tests
Use for:
- API endpoint authz/authn
- repository/service interactions
- background job dispatch and state changes
- object storage metadata persistence
- export generation pipeline

### 3. End-to-end tests
Minimum happy path should cover:
- create business
- add branch and channel
- upload source file
- confirm mapping template
- run normalization/validation
- surface issues in exception queue
- run reconciliation
- submit period for approval

## Must-test risk areas

- tenant data leakage
- duplicate upload/idempotency failures
- incorrect period close transitions
- issue actions on already-resolved issues
- stale approval state reuse
- file parsing edge cases
- CSV/XLSX date and amount coercion

## Sample-data-backed tests

Use the sample files in `samples/` to build parser and validation tests.

Required scenarios:
- clean POS upload
- delivery payout mismatch
- duplicate invoice numbers
- invalid TIN format
- VAT mismatch
- inactive branch import rejection or warning path

## Minimum CI gates

- frontend lint + typecheck + tests
- backend lint + typecheck + tests
- migration check
- OpenAPI schema validation
