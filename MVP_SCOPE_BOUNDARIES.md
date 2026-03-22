# MVP Scope Boundaries

## In scope

1. Business workspace creation
2. Branch and channel setup
3. CSV/XLSX file upload
4. Import batches and parsed row persistence
5. Mapping suggestions and mapping template confirmation
6. Canonical normalization
7. Validation rule pack v1
8. Reconciliation run v1
9. Exception queue with action states
10. Approval-aware period close
11. Export packs and audit trail
12. Internal notifications for key workflow events

## Out of scope

- direct POS or marketplace integrations
- invoice issuance
- BIR accreditation workflow
- customer billing/subscription portal
- mobile apps
- public APIs for third parties
- generalized rule builder
- AI autopilot for compliance decisions
- OCR-first ingestion strategy

## Product constraints Codex must respect

- AI mapping is assistive only.
- Risky fixes must require explicit confirmation.
- Approval/close state transitions must be explicit and persisted.
- Period close must never be silently reversible.
- Exports must remain reproducible from stored inputs and state.
