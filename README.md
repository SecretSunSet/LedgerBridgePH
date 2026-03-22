# LedgerBridge PH

LedgerBridge PH is an F&B-focused reconciliation and compliance-readiness SaaS for Philippine SMBs. This repository now contains both the source planning pack and the first runtime bootstrap for the monorepo.

## Bootstrap stack

- Frontend: Next.js App Router, TypeScript, Tailwind CSS
- Backend: FastAPI, Python 3.12, Pydantic settings
- Workspace: `pnpm` + Turbo
- Python workflow: `uv`
- Local dependencies: PostgreSQL 16, Redis 7, MinIO
- CI: GitHub Actions

## Repository layout

- `apps/web` — Next.js bootstrap surface on port `3000`
- `apps/api` — FastAPI bootstrap service on port `8000`
- `packages/ui` — shared UI primitives for the bootstrap web surface
- `packages/shared-types` — shared TypeScript response types
- `packages/config` — shared ESLint, Prettier, and TypeScript config
- `docs/core`, `database`, `openapi`, `samples`, `tasks` — source planning and contract assets

## Prerequisites

- Node.js 22 LTS recommended
- `pnpm` available via Corepack or global install
- Python 3.12
- `uv`
- Docker Compose v2

## Local startup

1. Copy the shared local dependency defaults:

   ```bash
   cp .env.example .env
   ```

2. Copy the web and API service env files:

   ```bash
   cp apps/web/.env.example apps/web/.env.local
   cp apps/api/.env.example apps/api/.env
   ```

3. Start local infrastructure:

   ```bash
   docker compose up -d
   ```

4. Install workspace dependencies:

   ```bash
   pnpm install
   ```

5. Apply the Task 01 identity schema and local seed data:

   ```bash
   pnpm --filter @ledgerbridge/api db:migrate
   pnpm --filter @ledgerbridge/api db:seed
   ```

6. Start the web and API together:

   ```bash
   pnpm dev
   ```

## Local URLs

- Web: `http://localhost:3000`
- API: `http://localhost:8000`
- Health: `http://localhost:8000/healthz`
- Ready: `http://localhost:8000/readyz`
- PostgreSQL: `127.0.0.1:55432`
- MinIO Console: `http://localhost:9001`

## Command matrix

### Root

- `pnpm dev` — run web and API in parallel
- `pnpm build` — run workspace build scripts
- `pnpm lint` — run workspace lint scripts
- `pnpm typecheck` — run workspace typecheck scripts
- `pnpm test` — run workspace test scripts
- `pnpm format` — verify Prettier formatting
- `pnpm openapi:validate` — lint the OpenAPI contract

### Web

- `pnpm --filter @ledgerbridge/web dev`
- `pnpm --filter @ledgerbridge/web build`
- `pnpm --filter @ledgerbridge/web lint`
- `pnpm --filter @ledgerbridge/web typecheck`
- `pnpm --filter @ledgerbridge/web test`

### API

- `pnpm --filter @ledgerbridge/api dev`
- `pnpm --filter @ledgerbridge/api build`
- `pnpm --filter @ledgerbridge/api db:migrate`
- `pnpm --filter @ledgerbridge/api db:seed`
- `pnpm --filter @ledgerbridge/api lint`
- `pnpm --filter @ledgerbridge/api typecheck`
- `pnpm --filter @ledgerbridge/api test`

## Source-of-truth build order

1. Read `AGENTS.md`
2. Read `STACK_DECISIONS.md`
3. Read `MVP_SCOPE_BOUNDARIES.md`
4. Read `REPO_STRUCTURE.md`
5. Read `docs/core/LedgerBridge_PH_System_Design_Engineering_Spec.md`
6. Read `database/LedgerBridge_PH_Database_Initial_Schema.sql`
7. Read `openapi/LedgerBridge_PH_OpenAPI_v1.yaml`
8. Execute task packs in `tasks/` from lowest number upward

## Current bootstrap scope

- The web app exposes a bootstrap status page that checks the API readiness contract.
- The API exposes `GET /healthz`, `GET /readyz`, `GET /v1/me`, `GET /v1/me/memberships`, and business membership management endpoints.
- Docker Compose only manages local dependencies, not the app processes.
- PostgreSQL is published on host port `55432` so the bootstrap stack stays isolated from any existing local Postgres on `5432` or `5433`.
- Task Pack 01 adds DB-backed auth tenancy scaffolding with explicit migration and seed commands; deeper business domain CRUD and workers are still deferred to later task packs.
