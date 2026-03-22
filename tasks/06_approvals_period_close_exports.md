# Task Pack 06 — Approvals, Period Close, and Exports

## Goal
Implement the governance layer needed for controlled close and audit-safe outputs.

## Deliverables
- reporting periods
- approval steps and states
- period close precheck endpoint
- close/submit-for-approval actions
- export pack generation
- audit event viewer/API

## Acceptance criteria
- blocked period cannot close without required approvals
- locked periods are read-only
- export pack references exact source state and timestamps
- critical actions emit audit events
