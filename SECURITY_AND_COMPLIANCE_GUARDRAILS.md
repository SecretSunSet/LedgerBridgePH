# Security and Compliance Guardrails

## Tenant safety

- Every business-scoped query must filter by `business_id`.
- Object IDs alone are not authorization.
- Never trust client-provided role claims without server-side membership checks.

## File handling

- Store object metadata, checksum, mime type, uploader, and business scope.
- Reject unsupported file types.
- Preserve original file untouched.
- Never overwrite raw uploads; create new source files and link them.

## Audit

Emit immutable audit events for:
- login and support impersonation events
- business/workspace updates
- branch/channel changes
- mapping confirmation
- issue actions
- approval decisions
- period close transitions
- export generation and download access

## Sensitive workflow rules

- Low-risk fixes may be suggested automatically but still require explicit mutation endpoints.
- Period close must be guarded by state checks and approval records.
- Read-only locked periods must not be silently mutated.
- Any post-close override should be treated as a future feature, not MVP default behavior.

## Data handling

- Use UTC storage for timestamps.
- Mask secrets in logs.
- Avoid storing unnecessary PII in logs or client error payloads.
- Support admin access must be explicitly logged and feature-flagged.

## Operational readiness

- Add request ids to logs and API responses.
- Track background job failures with retry counters and dead-letter handling strategy.
- Expose import/reconciliation/export job state clearly for operators.
