# Recommended Repository Structure

```text
ledgerbridge-ph/
├── AGENTS.md
├── README.md
├── docker-compose.yml
├── .github/
│   └── workflows/
├── apps/
│   ├── web/
│   │   ├── app/
│   │   ├── components/
│   │   ├── features/
│   │   ├── lib/
│   │   ├── tests/
│   │   └── package.json
│   └── api/
│       ├── app/
│       │   ├── api/
│       │   ├── core/
│       │   ├── domain/
│       │   ├── services/
│       │   ├── workers/
│       │   ├── repositories/
│       │   ├── schemas/
│       │   └── main.py
│       ├── tests/
│       └── pyproject.toml
├── packages/
│   ├── shared-types/
│   ├── ui/
│   └── config/
├── database/
│   ├── migrations/
│   ├── seeds/
│   └── schema/
├── openapi/
├── docs/
│   ├── core/
│   ├── decisions/
│   └── runbooks/
├── samples/
├── scripts/
└── infra/
```

## Backend module boundaries

Keep the backend as a modular monolith with these domain-oriented modules:
- identity
- tenancy
- branches
- channels
- imports
- mapping
- normalization
- validation
- reconciliation
- exceptions
- approvals
- period_close
- exports
- audit
- notifications

## Frontend feature boundaries

Mirror product modules in `apps/web/features/`:
- auth
- workspace
- branches
- channels
- imports
- mapping
- exceptions
- reconciliation
- period-close
- reports
- settings

## Important rule

Do not bury critical business logic in frontend helpers or route handlers. Route handlers should orchestrate. Domain services should decide.
