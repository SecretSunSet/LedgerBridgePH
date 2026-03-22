# Task Execution Protocol for Codex

## How work should be assigned

Assign one narrow task or one task pack at a time.

Good example:
- Implement business membership RBAC, tenant guards, and tests for `/v1/me` and `/v1/businesses/{id}/branches`.

Bad example:
- Build LedgerBridge MVP.

## Required output per task

Codex should provide:
1. short plan
2. files changed
3. assumptions made
4. tests added/updated
5. commands run
6. result summary
7. unresolved follow-ups

## Required behavior

- Read relevant docs before coding.
- Prefer existing patterns over introducing a new pattern.
- Do not silently rename domain concepts.
- Call out schema or API contract deviations before implementing them.
- Do not fake integrations; stub them behind clear interfaces.

## Completion gate

A task should be considered complete only if:
- code builds
- tests pass
- migration files exist if schema changed
- API docs/types are updated if contracts changed
- sample fixtures are updated if parsing logic changed

## Suggested sequence

1. repo scaffold
2. auth + tenancy
3. workspace/branches/channels
4. upload pipeline
5. mapping templates
6. normalization/validation
7. exceptions
8. reconciliation
9. period close + approvals
10. exports + audit hardening
