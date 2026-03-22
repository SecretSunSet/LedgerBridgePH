# Stack Decisions

## Locked decisions for MVP v1

### Frontend
- Next.js App Router
- TypeScript strict mode
- Tailwind CSS
- Component primitives via a small internal UI library or shadcn-style primitives
- React Query (or equivalent) for data fetching and cache invalidation
- Zod for client validation and contract-safe forms

### Backend
- FastAPI
- Python 3.12
- Pydantic v2 models
- SQLAlchemy 2.x + Alembic migrations
- Background workers via Celery or Dramatiq
- Redis as broker and short-lived cache/idempotency store

### Data and storage
- PostgreSQL 16 as system of record
- S3-compatible object storage for uploads and exports
- Checksums stored for uploaded files
- JSONB allowed for source row payloads, rule metadata, and summaries, but core domain fields stay relational

### Auth and security
- Managed authentication provider with JWT bearer tokens
- Membership + role-based access control enforced in API layer
- Support-admin access behind explicit feature flag and mandatory audit events

### Infrastructure
- Monorepo
- Dockerized local dev
- GitHub Actions CI
- Managed deployment for web/API/workers/postgres/redis/object storage
- Sentry + structured logs + trace ids

## Deferred decisions

These are intentionally not locked for MVP and should not block the build:
- direct POS connectors
- marketplace direct API integrations
- full event bus architecture
- no-code customer-authored rule builder
- real-time collaboration
- native mobile clients
