# LedgerBridge PH  
## Database Schema Package  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay

> **Purpose**  
> This package turns the approved architecture and engineering spec into an implementation-ready database design for MVP v1. It defines the persistence model, naming standards, table responsibilities, key constraints, indexes, partitioning and retention strategy, migration order, and first-pass PostgreSQL DDL.

## 1. Design Goals

The schema is designed to support five non-negotiables:

1. **Multi-tenant safety** using `business_id` on every business-scoped row.
2. **Full lineage** from raw file to parsed row, mapped data, normalized record, validation output, reconciliation result, exception, approval, export, and audit event.
3. **Workflow state clarity** using explicit state columns and immutable history where required.
4. **Operational speed** for common queries on imports, issues, reconciliation, period close, and audit review.
5. **Managed-stack pragmatism** for an MVP modular monolith backed by PostgreSQL 16.

## 2. Database Standards

### 2.1 Naming conventions

- table names: plural snake_case
- primary keys: `id` as UUID
- foreign keys: `<entity>_id`
- timestamps: `created_at`, `updated_at`
- soft archive where needed: `archived_at`
- actor columns: `created_by`, `updated_by`
- immutable event tables do **not** use `updated_at`
- lookup or state fields use lowercase enum text

### 2.2 UUID strategy

- use UUIDv7 where available for improved insert locality
- fallback to UUIDv4 if library/runtime support is not ready at build start
- never expose sequential numeric ids externally

### 2.3 Time handling

- store timestamps as `timestamptz`
- store business date boundaries separately where needed:
  - `start_date`
  - `end_date`
  - `transaction_date`
- business-local rendering happens in the application layer using the workspace timezone

### 2.4 Money handling

- store money values as `numeric(18,2)`
- do not use floating point for financial totals
- percentages and ratios use `numeric(9,4)` unless an exact integer basis-point model is preferred

### 2.5 JSON usage rules

JSONB is allowed only when:
- source payload structure is variable
- summary snapshots must be preserved
- event metadata is append-only and heterogeneous

Core relational facts must stay in typed columns.

## 3. Multi-Tenancy Model

LedgerBridge PH uses a **shared-schema multi-tenant** model.

### 3.1 Tenant boundary

- `businesses` is the tenant root
- every business-scoped table includes `business_id`
- queries in the application layer must be scoped to the authenticated membership's `business_id`

### 3.2 Enforcement strategy for MVP

**Primary control:** application-level tenant scoping in the API layer  
**Secondary control:** repository/query helpers that always require `business_id`  
**Future option:** PostgreSQL RLS once operational complexity is justified

### 3.3 Support access

Internal support access must never bypass tenant boundaries silently. Support tooling should:
- require explicit support session start
- log reason and actor
- create audit events for every privileged read/write action

## 4. Persistence Domains

The schema is organized into 10 domains:

1. identity and tenancy
2. organization and workspace setup
3. file ingestion
4. mapping and normalization
5. validation
6. reconciliation
7. exceptions and resolution
8. approvals and period close
9. exports and reporting
10. audit, jobs, and notifications

## 5. Table Inventory

### 5.1 Identity and tenancy

| Table | Responsibility | Notes |
|---|---|---|
| `app_users` | local user profile mirror for auth provider identities | one row per authenticated user |
| `businesses` | tenant root | workspace identity and core settings |
| `memberships` | user-to-business role link | supports RBAC and support access |

### 5.2 Organization setup

| Table | Responsibility |
|---|---|
| `branches` | physical business units / outlets |
| `channels` | sales channels such as walk-in, pickup, GrabFood |
| `source_definitions` | expected inbound source configurations |

### 5.3 Reporting and governance

| Table | Responsibility |
|---|---|
| `reporting_periods` | governance boundary for imports, reconciliation, close |
| `approval_steps` | approvals for issue classes, reconciliation runs, period close |
| `period_close_checks` | optional materialized close gate results for faster UI rendering |

### 5.4 File ingestion

| Table | Responsibility |
|---|---|
| `source_files` | stored binaries and metadata |
| `import_batches` | one logical processing run per uploaded file |
| `parsed_rows` | raw parsed row payloads from source file |
| `batch_state_history` | immutable batch transition history |

### 5.5 Mapping and normalization

| Table | Responsibility |
|---|---|
| `mapping_templates` | stable mapping template family |
| `mapping_template_versions` | versioned template definitions |
| `mapping_decisions` | column-to-canonical mapping choices |
| `normalized_records` | canonical transaction-like rows |

### 5.6 Validation

| Table | Responsibility |
|---|---|
| `validation_results` | outputs from validation rules |
| `rule_runs` | execution batch for validation/reconciliation packs |

### 5.7 Reconciliation

| Table | Responsibility |
|---|---|
| `reconciliation_runs` | top-level run context |
| `reconciliation_items` | grouped comparison outputs |
| `reconciliation_links` | linkage from recon item to normalized records or sources |

### 5.8 Exceptions and collaboration

| Table | Responsibility |
|---|---|
| `exception_issues` | actionable queue items |
| `exception_links` | links from issues to records, results, items, or batches |
| `notes` | comments and system/user notes |
| `issue_actions` | immutable resolution/ignore/reopen trail |

### 5.9 Exports and reporting

| Table | Responsibility |
|---|---|
| `export_packs` | generated bundles and output metadata |
| `saved_views` | optional user filter presets for MVP+ |

### 5.10 Operations

| Table | Responsibility |
|---|---|
| `audit_events` | append-only audit trail |
| `job_runs` | worker execution history |
| `notifications` | user notifications / delivery state |

## 6. Canonical Record Strategy

`normalized_records` is the center of the operational data model.

Each row must preserve:

- `business_id`
- `import_batch_id`
- `source_file_id`
- `source_row_number`
- `reporting_period_id`
- `branch_id`
- `channel_id`
- core canonical fields
- normalization metadata
- hash/idempotency markers

### 6.1 Canonical MVP fields

- `record_type`
- `transaction_date`
- `document_number`
- `external_reference`
- `branch_id`
- `channel_id`
- `customer_name`
- `customer_tin`
- `gross_amount`
- `discount_amount`
- `vat_amount`
- `net_amount`
- `payment_method`
- `currency_code`
- `status`
- `is_void`
- `is_refund`
- `source_row_hash`
- `raw_snapshot`

### 6.2 Why one canonical table in MVP

A single canonical table keeps the pipeline understandable and allows:
- consistent validation
- simpler reconciliation joins
- faster exports
- easier tracing

If later use cases diverge materially, this can split into specialized subtypes backed by one logical canonical interface.

## 7. State Strategy

State-bearing tables use enum columns with strict values for operational clarity.

### 7.1 Tables with state columns

- `memberships.status`
- `branches.status`
- `channels.status`
- `source_definitions.status`
- `reporting_periods.close_state`
- `source_files.status`
- `import_batches.state`
- `mapping_templates.state`
- `mapping_template_versions.state`
- `reconciliation_runs.state`
- `exception_issues.state`
- `approval_steps.state`
- `export_packs.state`
- `notifications.status`
- `job_runs.status`

### 7.2 History requirements

For workflow-heavy entities, current state is not enough. MVP must also preserve state history for:

- `import_batches`
- `exception_issues`
- `reconciliation_runs`
- `reporting_periods`
- `approval_steps`

MVP can implement this with:
- dedicated history tables where needed, and/or
- `audit_events` with structured state-transition metadata

## 8. Indexing Strategy

### 8.1 Global index rules

Every business-scoped table should have:

- primary key index on `id`
- selective index on `business_id`
- composite indexes for top list views and scoped lookups

### 8.2 High-value indexes by table

| Table | Recommended indexes |
|---|---|
| `memberships` | `(business_id, user_id) unique`, `(user_id, status)` |
| `branches` | `(business_id, status)`, `(business_id, code) unique` |
| `channels` | `(business_id, status)`, `(business_id, name)` |
| `reporting_periods` | `(business_id, start_date, end_date)`, `(business_id, close_state)` |
| `source_files` | `(business_id, checksum)`, `(business_id, created_at desc)` |
| `import_batches` | `(business_id, reporting_period_id, state)`, `(business_id, source_type, created_at desc)` |
| `parsed_rows` | `(import_batch_id, row_number) unique` |
| `mapping_templates` | `(business_id, source_type, state)` |
| `mapping_template_versions` | `(mapping_template_id, version_no) unique`, `(mapping_template_id, state)` |
| `normalized_records` | `(business_id, reporting_period_id, branch_id)`, `(business_id, transaction_date)`, `(import_batch_id)`, `(document_number)`, `(source_row_hash)` |
| `validation_results` | `(business_id, reporting_period_id, severity)`, `(rule_run_id)`, `(record_id)` |
| `reconciliation_runs` | `(business_id, reporting_period_id, created_at desc)`, `(business_id, state)` |
| `reconciliation_items` | `(reconciliation_run_id, branch_id)`, `(reconciliation_run_id, severity)` |
| `exception_issues` | `(business_id, state, severity)`, `(business_id, reporting_period_id, state)`, `(owner_user_id, state)` |
| `approval_steps` | `(business_id, parent_type, parent_id)`, `(approver_user_id, state)` |
| `export_packs` | `(business_id, reporting_period_id, type)`, `(business_id, state)` |
| `audit_events` | `(business_id, occurred_at desc)`, `(object_type, object_id)`, `(actor_user_id, occurred_at desc)` |
| `job_runs` | `(job_type, status, created_at desc)`, `(correlation_id)` |

### 8.3 Full-text search

MVP should avoid premature search infrastructure. Use PostgreSQL `tsvector` only where needed for:
- issue search
- audit search
- branch/channel name search

## 9. Partitioning and Retention

### 9.1 MVP partitioning stance

Do **not** partition most tables in the initial release.

Start unpartitioned for:
- simplicity
- lower migration friction
- easier local development

### 9.2 Partition candidates for later

When data volume warrants it, first candidates are:
- `parsed_rows`
- `normalized_records`
- `validation_results`
- `audit_events`

Recommended partition key:
- monthly by `created_at` or `transaction_date`, depending on query profile

### 9.3 Retention policy

| Data class | MVP retention |
|---|---|
| audit events | indefinite |
| exports metadata | indefinite |
| source file metadata | indefinite |
| source binaries | configurable, default 18 months |
| parsed rows | 12 months active, archive-ready after |
| normalized records | indefinite |
| job runs | 180 days active |
| notifications | 180 days active |

## 10. Migration Strategy

### 10.1 Migration principles

- migrations are forward-only
- no manual schema drift in shared environments
- every migration must be reversible at the operational level even if not literally down-migrated
- use feature flags if application rollout needs to straddle schema changes

### 10.2 Recommended migration order

1. enum types
2. identity and tenancy
3. organization setup
4. reporting periods
5. source files and import batches
6. parsed rows and batch history
7. mapping templates and decisions
8. normalized records
9. rule runs and validation results
10. reconciliation tables
11. exception tables
12. approvals and period close checks
13. export packs
14. audit events, job runs, notifications
15. indexes and optional views

## 11. DDL Package Contents

This schema package includes:

- `LedgerBridge_PH_Database_Initial_Schema.sql`
- `LedgerBridge_PH_Domain_ERD.mmd`
- this overview document

## 12. PostgreSQL DDL Notes

### 12.1 Selected implementation choices

- use PostgreSQL enum types for operational states
- use generated `updated_at` triggers through application or DB trigger helper
- use `jsonb` for `raw_snapshot`, `summary_json`, and event metadata
- store large binaries outside PostgreSQL in object storage
- use `bytea` only for rare small artifacts if ever needed

### 12.2 Trigger policy

Prefer application-maintained `updated_at` in MVP.  
Use DB triggers only if drift appears in practice.

## 13. Risks and Mitigations

| Risk | Why it matters | Mitigation |
|---|---|---|
| overusing JSONB | weakens queryability and constraints | keep JSONB only for variable payloads |
| missing tenant filters | data leak risk | repo helpers + test coverage + code review rule |
| too many enums too early | migration friction | limit enums to core stable states |
| parsed row growth | storage cost | retention + future partitioning |
| duplicate normalized rows | bad reconciliation and exports | row hash + idempotency checks + batch retry strategy |

## 14. Build Notes for Engineering

Use this package as the starting point, not as a prison.  
The engineering team may adjust:
- nullable vs non-nullable details
- enum names
- index composition
- helper tables for performance

But they should not violate:
- tenant boundary rules
- lineage requirements
- auditability
- canonical record strategy

## 15. Recommended Next Technical Deliverables

After this package, the next engineering assets should be:

1. repository migration scaffolds
2. SQLAlchemy / Prisma / Drizzle models
3. seed fixtures for demo workspaces
4. query plans for list-heavy screens
5. period-close materialized summary views if needed