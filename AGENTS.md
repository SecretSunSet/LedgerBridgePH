# AGENTS.md

## Product identity

LedgerBridge PH is an F&B-focused reconciliation and compliance-readiness SaaS for Philippine SMBs. MVP v1 is **not** a POS replacement, **not** a full accounting ledger, and **not** an invoice issuance engine.

## Primary product goal

Help multi-branch operators ingest messy sales files, map them into a canonical model, validate them, reconcile them, surface exceptions, and close reporting periods with traceability and audit safety.

## Non-negotiable rules

1. **Tenant isolation is mandatory.** Every business-scoped record must carry `business_id`. Never return or mutate cross-tenant data.
2. **Auditability beats convenience.** State-changing actions must be traceable. Keep append-only audit events for critical actions.
3. **Lineage is mandatory.** Any normalized record, validation result, issue, reconciliation item, or export must be traceable back to source batch and raw row where applicable.
4. **Human approval for sensitive actions.** AI or automation may suggest, not silently finalize, mapping changes, issue resolution, approvals, or close actions.
5. **Async for heavy work.** Parsing, normalization, validation, reconciliation, export generation, and notification fan-out run in background jobs.
6. **Idempotency where retries are likely.** Upload finalize, job dispatch, export generation, and approval mutation endpoints must be safe against duplicate requests.
7. **No product invention beyond approved scope.** Do not add billing, native mobile, generalized no-code rule builders, direct POS integrations, or invoice issuance to MVP.
8. **Prefer boring architecture.** Keep the MVP monolithic at the backend service level with clear modules. Do not introduce microservices unless explicitly requested.

## Locked MVP stack

- Frontend: Next.js + TypeScript + Tailwind CSS
- Backend: FastAPI + Python 3.12
- Database: PostgreSQL 16
- Queue/Broker: Redis
- Workers: Celery or Dramatiq
- Object storage: S3-compatible bucket
- Auth: managed auth provider with JWT session claims
- API style: REST, OpenAPI-first
- Infra: containerized apps on managed hosting

## Coding rules

- Use strict typing in both frontend and backend.
- Keep domain logic in backend service modules, not in controllers/routes.
- Keep SQL/migrations explicit and reviewable.
- Prefer small composable modules over giant utility files.
- Do not place tenant checks only in the UI; enforce them in API/service layers.
- Avoid “magic” background state changes. Persist job state transitions clearly.
- Store timestamps in UTC. Render business-local time in the UI using tenant timezone.
- Use Philippine Peso (`PHP`) as default currency for MVP, but keep currency columns explicit.

## UI/UX rules during build

- Respect existing workflows and approved screen structure.
- It is acceptable to ship rough visual polish in early internal builds.
- It is not acceptable to ship unclear workflow states.
- Always expose blocked states, reasons, and next actions.
- Use copy that implies review and confirmation, not blind automation.

## Testing expectations

- New backend modules need unit tests for core business logic.
- New API endpoints need integration tests.
- Critical workflows need end-to-end happy-path coverage.
- Multi-tenant authorization must be tested.
- Import parsing and mapping must be tested with provided sample files.

## Definition of done

Work is not done unless:
- code is committed in the correct module
- tests pass locally/CI
- migrations are included when schema changed
- sample payloads or fixtures are updated when relevant
- a concise implementation summary is written
- any assumptions or deviations are explicitly called out

## When uncertain

- Follow the engineering spec first.
- Follow the database schema package second.
- Follow the OpenAPI contract third.
- Ask for clarification only if the ambiguity would change data integrity, permissions, or workflow state behavior.
