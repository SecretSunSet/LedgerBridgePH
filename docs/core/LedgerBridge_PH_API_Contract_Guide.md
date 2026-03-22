# LedgerBridge PH  
## API Contract Guide  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay

> **Purpose**  
> This guide explains the HTTP API contract for MVP v1. It is the human-readable companion to `LedgerBridge_PH_OpenAPI_v1.yaml`.

## 1. Contract Principles

1. **Tenant-scoped by default**  
   Every business operation is scoped under `/v1/businesses/{businessId}` unless there is a clear cross-business session primitive.
2. **Async for heavy work**  
   File parsing, validation, reconciliation, export generation, and period-close checks are job-backed.
3. **Stable envelopes**  
   Success, error, list, and async operation payloads use consistent envelopes.
4. **Human-controlled workflow**  
   AI only suggests mappings or low-risk fixes; state-changing endpoints require explicit user action.
5. **Idempotent writes where retries are likely**  
   Creation endpoints that can be retried must support `Idempotency-Key`.

## 2. Authentication and Authorization

### 2.1 Authentication

Authentication is handled by the managed auth layer. The API receives:
- bearer JWT access token
- authenticated subject id
- optional session claims

### 2.2 Authorization

Authorization is enforced in the API using:
- business membership lookup
- role-based permission matrix
- object-level business ownership checks

### 2.3 Role expectations

| Role | Common abilities |
|---|---|
| tenant_admin | full workspace control |
| finance_manager | import, reconcile, resolve, submit for approval |
| bookkeeper | upload, mapping review, issue triage |
| approver | approve sensitive actions and period close |
| viewer | read-only screens and exports |
| support_admin | support-only scoped access with explicit audit logging |

## 3. Core Envelope Shapes

### 3.1 Success

```json
{
  "data": {},
  "meta": {
    "requestId": "req_01H...",
    "timestamp": "2026-03-22T09:30:12Z"
  }
}
```

### 3.2 Error

```json
{
  "error": {
    "code": "IMPORT_BATCH_INVALID_STATE",
    "message": "Batch cannot be normalized before mapping is confirmed.",
    "details": {
      "currentState": "parsed"
    }
  },
  "meta": {
    "requestId": "req_01H...",
    "timestamp": "2026-03-22T09:31:03Z"
  }
}
```

### 3.3 List

```json
{
  "data": [],
  "meta": {
    "requestId": "req_01H...",
    "timestamp": "2026-03-22T09:31:03Z",
    "pagination": {
      "nextCursor": "eyJjcmVhdGVkQXQiOiIyMDI2LTAz...",
      "hasMore": true
    }
  }
}
```

### 3.4 Async job response

```json
{
  "data": {
    "jobId": "job_01J...",
    "status": "queued",
    "targetType": "import_batch",
    "targetId": "imp_01J..."
  },
  "meta": {
    "requestId": "req_01H..."
  }
}
```

## 4. API Areas

### 4.1 Session and current user

- `GET /v1/me`
- `GET /v1/me/memberships`

### 4.2 Business and workspace setup

- `POST /v1/businesses`
- `GET /v1/businesses/{businessId}`
- `PATCH /v1/businesses/{businessId}`
- `GET /v1/businesses/{businessId}/memberships`
- `POST /v1/businesses/{businessId}/memberships`

### 4.3 Branches and channels

- `GET /v1/businesses/{businessId}/branches`
- `POST /v1/businesses/{businessId}/branches`
- `GET /v1/businesses/{businessId}/branches/{branchId}`
- `PATCH /v1/businesses/{businessId}/branches/{branchId}`
- `GET /v1/businesses/{businessId}/channels`
- `POST /v1/businesses/{businessId}/channels`
- `PATCH /v1/businesses/{businessId}/channels/{channelId}`

### 4.4 Reporting periods

- `GET /v1/businesses/{businessId}/reporting-periods`
- `POST /v1/businesses/{businessId}/reporting-periods`
- `GET /v1/businesses/{businessId}/reporting-periods/{periodId}`
- `PATCH /v1/businesses/{businessId}/reporting-periods/{periodId}`

### 4.5 Files and imports

- `POST /v1/businesses/{businessId}/uploads/initiate`
- `POST /v1/businesses/{businessId}/uploads/complete`
- `GET /v1/businesses/{businessId}/import-batches`
- `GET /v1/businesses/{businessId}/import-batches/{batchId}`
- `POST /v1/businesses/{businessId}/import-batches/{batchId}/retry`

### 4.6 Mapping

- `GET /v1/businesses/{businessId}/import-batches/{batchId}/mapping-suggestions`
- `POST /v1/businesses/{businessId}/import-batches/{batchId}/mapping-confirmations`
- `GET /v1/businesses/{businessId}/mapping-templates`
- `POST /v1/businesses/{businessId}/mapping-templates`
- `POST /v1/businesses/{businessId}/mapping-templates/{templateId}/activate`

### 4.7 Validation and reconciliation

- `POST /v1/businesses/{businessId}/import-batches/{batchId}/run-validation`
- `GET /v1/businesses/{businessId}/validation-results`
- `POST /v1/businesses/{businessId}/reconciliation-runs`
- `GET /v1/businesses/{businessId}/reconciliation-runs`
- `GET /v1/businesses/{businessId}/reconciliation-runs/{runId}`
- `POST /v1/businesses/{businessId}/reconciliation-runs/{runId}/submit`

### 4.8 Exceptions

- `GET /v1/businesses/{businessId}/issues`
- `GET /v1/businesses/{businessId}/issues/{issueId}`
- `POST /v1/businesses/{businessId}/issues/{issueId}/actions`
- `GET /v1/businesses/{businessId}/issues/{issueId}/notes`
- `POST /v1/businesses/{businessId}/issues/{issueId}/notes`

### 4.9 Period close and approvals

- `GET /v1/businesses/{businessId}/reporting-periods/{periodId}/close-status`
- `POST /v1/businesses/{businessId}/reporting-periods/{periodId}/submit-close`
- `GET /v1/businesses/{businessId}/approval-steps`
- `POST /v1/businesses/{businessId}/approval-steps/{approvalStepId}/decide`

### 4.10 Exports and audit

- `POST /v1/businesses/{businessId}/export-packs`
- `GET /v1/businesses/{businessId}/export-packs`
- `GET /v1/businesses/{businessId}/export-packs/{exportPackId}`
- `GET /v1/businesses/{businessId}/audit-events`

## 5. Endpoint Notes

### 5.1 Upload flow

The upload flow is split into two steps:

1. `uploads/initiate` returns upload target and metadata token
2. client uploads directly to object storage
3. `uploads/complete` finalizes metadata and creates the `import_batch`

This prevents the API from becoming the binary upload bottleneck.

### 5.2 Mapping flow

The mapping flow supports:
- deterministic suggestions
- AI suggestions with confidence
- user confirmation
- save-as-template
- later template version activation

The API must always return the source of each suggestion:
- `rules`
- `ai_suggestion`
- `user_confirmed`

### 5.3 Issue actions

Issue mutation uses a single action endpoint to keep workflow changes explicit.

Allowed actions in MVP:
- `assign`
- `review`
- `resolve`
- `approve_exception`
- `ignore`
- `reopen`

### 5.4 Period close flow

`submit-close` does not always close immediately.

It may:
- return a blocking response
- move the period to `pending_approver`
- or finalize close if approvals and checks are already satisfied

## 6. Pagination

Use cursor-based pagination for:
- import batches
- validation results
- issues
- audit events
- exports

Do not use offset pagination for high-volume operational lists.

## 7. Filtering

### 7.1 Issues

Supported filters:
- `state`
- `severity`
- `branchId`
- `sourceType`
- `importBatchId`
- `ownerUserId`
- `reportingPeriodId`
- `search`

### 7.2 Import batches

Supported filters:
- `state`
- `sourceType`
- `reportingPeriodId`
- `createdBy`
- `search`

### 7.3 Audit events

Supported filters:
- `eventType`
- `objectType`
- `actorUserId`
- `occurredAfter`
- `occurredBefore`

## 8. Idempotency

The following endpoints must accept `Idempotency-Key`:
- create business
- initiate upload
- complete upload
- create reporting period
- create reconciliation run
- create export pack
- decide approval step

## 9. API Error Codes

Recommended stable codes:

| Code | Meaning |
|---|---|
| `AUTH_REQUIRED` | caller is not authenticated |
| `FORBIDDEN` | caller lacks permission |
| `BUSINESS_NOT_FOUND` | tenant root missing or not visible |
| `IMPORT_BATCH_NOT_FOUND` | import batch missing |
| `IMPORT_BATCH_INVALID_STATE` | illegal transition |
| `MAPPING_REQUIRED` | batch cannot proceed without confirmed mapping |
| `VALIDATION_BLOCKING_ISSUES` | action blocked by validation severity threshold |
| `RECONCILIATION_THRESHOLD_NOT_MET` | submit/close blocked by thresholds |
| `APPROVAL_REQUIRED` | workflow requires approval before completion |
| `CONFLICT` | idempotent write or version conflict |
| `RATE_LIMITED` | request throttled |
| `INTERNAL_ERROR` | unexpected failure |

## 10. Webhook Strategy

MVP does not expose public outbound webhooks by default.

Future candidates:
- export ready
- approval decided
- period closed
- import failed

## 11. Versioning

- base path: `/v1`
- additive changes are preferred
- breaking changes require `/v2` or explicit partner version negotiation

## 12. Implementation Notes

- FastAPI should own request/response models with Pydantic
- OpenAPI spec should be generated and then curated where examples need improvement
- business and object authorization checks belong in service/repository boundaries, not only in route handlers