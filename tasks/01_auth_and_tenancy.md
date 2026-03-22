# Task Pack 01 — Authentication, Tenancy, and RBAC

## Goal
Implement secure user identity, business membership, and tenant-safe access controls.

## Deliverables
- user and membership models
- auth middleware/dependency
- business-scoped authorization helpers
- `/v1/me` and membership endpoints
- tests for unauthorized and cross-tenant access

## Acceptance criteria
- authenticated user can list own memberships
- user cannot access another business via direct id guessing
- roles are enforced for write actions
