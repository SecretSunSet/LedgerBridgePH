# Codex Session Prompt Templates

## Prompt 1 — Repo bootstrap

Read `AGENTS.md`, `STACK_DECISIONS.md`, `REPO_STRUCTURE.md`, and the core docs. Bootstrap the monorepo with Next.js web app, FastAPI API app, shared config package, Docker local stack, and CI. Do not implement product features yet. Return a short summary of files created, commands run, and any assumptions.

## Prompt 2 — Auth and tenancy

Read `AGENTS.md`, the engineering spec, the schema package, and OpenAPI contract. Implement managed-auth token verification, memberships, tenant guards, and `/v1/me` plus `/v1/businesses/{businessId}` access checks. Add tests for cross-tenant access denial.

## Prompt 3 — Upload to parsed rows vertical slice

Implement source file upload metadata, import batch creation, CSV/XLSX parsing, parsed row persistence, and batch state transitions. Use sample fixtures in `samples/`. Add tests for duplicate file retries and invalid file types.

## Prompt 4 — Mapping and normalization

Implement mapping templates, mapping decisions, a confirm-mapping endpoint, and normalization into canonical records. Keep AI hooks behind an interface; do not implement provider-specific AI calls unless explicitly asked.

## Prompt 5 — Validation, issues, and reconciliation summary

Implement validation rule pack v1, issue creation, exceptions list filters, and reconciliation summary endpoints. Use explicit issue states and no silent resolution.
