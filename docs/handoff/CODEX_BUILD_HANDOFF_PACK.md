# Codex Build Handoff Pack

## Objective

Enable Codex to build LedgerBridge PH MVP v1 safely and incrementally.

## Success definition

The MVP should allow a pilot customer to:
- create a business workspace
- define branches and channels
- upload CSV/XLSX sales files
- confirm mapping templates
- process normalized records
- view validation/reconciliation issues
- resolve issues through explicit actions
- prepare a period for approval and close
- export a reproducible summary pack

## Build philosophy

- Do not optimize for architectural cleverness.
- Do optimize for traceability, safety, and predictable delivery.
- Build a modular monolith first.
- Keep the first vertical slice end-to-end as early as possible.

## Core documents to treat as source of truth

1. Technical Architecture Document
2. System Design / Engineering Specification
3. Database Schema Package
4. API Contract Guide + OpenAPI spec
5. Implementation Backlog
6. AGENTS.md in this package

## Critical implementation constraints

- Canonical data model comes before reporting logic.
- Lineage cannot be optional.
- Approval-aware close is a first-class workflow.
- Audit events are append-only.
- AI is assistive for mapping suggestions and explanations only.

## Suggested first milestone

Deliver a thin but working vertical slice covering:
- auth + tenant membership
- branch setup
- file upload
- import batch creation
- parsed rows persisted
- mapping template confirmation
- normalization job that creates canonical records
- exception list endpoint with sample issues
