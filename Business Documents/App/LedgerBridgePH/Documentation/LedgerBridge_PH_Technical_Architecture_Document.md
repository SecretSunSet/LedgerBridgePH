
# LedgerBridge PH  
## Technical Architecture Document  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay  

> **Document purpose**  
> This document defines the target technical architecture for LedgerBridge PH MVP v1: a reconciliation and compliance-readiness platform for Philippine SMBs, starting with multi-branch F&B operators. It focuses on architecture, service boundaries, deployment topology, security, data strategy, integration strategy, and operational readiness.

## 1. Executive Summary

LedgerBridge PH is intentionally architected as a **reconciliation and readiness layer**, not as a replacement POS and not as the first version of a BIR-accredited invoice issuing system. The system ingests messy sales and invoice-related files from branches and channels, maps them into a canonical transaction model, runs validation and reconciliation workflows, surfaces exceptions, supports period close, and exports accountant-ready and BIR-ready outputs.

The architecture is designed around five practical goals:

1. **Ship fast with a managed-stack MVP** using familiar web patterns and minimal infrastructure drag.
2. **Preserve data lineage** from raw uploaded file through mapped record, validation result, reconciliation run, and export.
3. **Keep humans in control** for compliance-sensitive decisions, while using AI only as an assistive layer for mapping and issue explanation.
4. **Support multi-branch, multi-channel operations** without overbuilding for enterprise scale on day one.
5. **Leave a clean migration path** from MVP managed infrastructure to a more consolidated production architecture later.

### 1.1 Architecture decision in one sentence

Build a **multi-tenant web SaaS** with a React/Next.js frontend, a Python/FastAPI backend, PostgreSQL as the system of record, Redis-backed background jobs, object storage for raw files and export packs, and an internal rules-and-workflow engine for mapping, validation, reconciliation, exceptions, approvals, and period close.

## 2. Business and Technical Context

### 2.1 Business context

LedgerBridge PH targets Philippine SMBs with recurring sales-data cleanup pain, especially businesses with:

- multiple branches
- multiple sales channels
- POS exports plus spreadsheets
- outside accountants
- month-end reconciliation stress

The product wedge is strongest where the business already has systems, but those systems do not agree.

### 2.2 Regulatory context shaping architecture

The current BIR direction matters because it increases pressure on businesses to maintain cleaner, more structured invoice and sales data. RR No. 11-2025 requires covered taxpayers to issue **system-generated invoices in structured invoice data** and clarifies that printed invoices without electronic reporting capability do not qualify as electronic invoices. RR No. 26-2025 extends the compliance period for covered taxpayers to **31 December 2026**. RMO No. 24-2023 also establishes accreditation expectations for sales machines/software, including subscription-based invoicing software.  
Because of that, the MVP architecture is deliberately centered on **readiness, reconciliation, and export preparation**, rather than acting as the official invoice issuance engine.  
See **Appendix A** for official source references.

### 2.3 Scope of this architecture

This document covers:

- MVP v1 web product architecture
- service boundaries
- deployment and environment topology
- data architecture
- security and audit controls
- non-functional requirements
- external integrations
- scale-up path

This document does **not** cover:

- final BIR accreditation architecture for invoice issuance
- native mobile apps
- general ledger or accounting platform design
- customizable customer-defined workflow engines

## 3. Architectural Principles

1. **Canonical first**  
   Every inbound source is transformed into a canonical model before downstream workflows.

2. **Lineage is mandatory**  
   Every cleaned or derived record must remain traceable to its originating file, batch, row, user action, or system action.

3. **Human approval for risky actions**  
   AI can suggest mappings or low-risk fixes. It cannot silently become the source of truth for compliance-sensitive changes.

4. **Async by default for heavy work**  
   File parsing, mapping inference, validation, reconciliation, export generation, and notifications run through background jobs.

5. **Managed infrastructure first**  
   MVP infrastructure should optimize for speed, reliability, and maintainability over theoretical cloud purity.

6. **Shared-schema multi-tenancy**  
   Use one logical product deployment with strong tenant isolation at the application and database layers.

7. **Code-backed rules before customer-authored rules**  
   Validation and reconciliation logic should start as versioned internal rule packs, not a no-code rule builder.

8. **Auditability over cleverness**  
   Every important action must be inspectable: who changed what, when, why, and from which state.

## 4. Reference Technology Stack

### 4.1 Recommended MVP stack

| Layer | Recommended technology | Why |
|---|---|---|
| Frontend | Next.js (React, TypeScript) | Fast product iteration, server rendering where useful, good DX |
| UI | Tailwind CSS + component library | Speed, consistency, easy theming |
| Backend API | FastAPI (Python 3.12) | Strong typing, good async story, familiar for data-heavy services |
| Background jobs | Celery or Dramatiq workers with Redis | Straightforward async execution for imports, validation, reconciliation, exports |
| Database | PostgreSQL 16 | Strong relational core, transactional integrity, JSON support |
| Cache / queue broker | Redis | Job broker, short-lived caching, rate limits, idempotency support |
| Object storage | S3-compatible storage / Supabase Storage | Raw files, derived files, export packs |
| Auth | Managed auth provider or Supabase Auth | Fast rollout, secure session handling, MFA path |
| Observability | Sentry + OpenTelemetry + structured logs | Error visibility, tracing, debugging |
| Deployment | Containerized services on managed platform | Simpler than Kubernetes for MVP |

### 4.2 Suggested MVP deployment mapping

- **Frontend:** Vercel or equivalent managed web deployment
- **API and workers:** container platform such as Cloud Run / Render / Fly / Railway
- **Database + storage + auth:** Supabase or equivalent managed PostgreSQL stack
- **Redis:** managed Redis service
- **Monitoring:** Sentry + uptime monitoring + log aggregation

### 4.3 Why not microservices yet

The product does not need fully separate independently deployed business microservices in MVP.  
Use a **modular monolith** with:

- one frontend app
- one backend API app
- one or more worker processes
- one database
- one object store
- one Redis service

This is easier to reason about, easier to test, and enough for the target MRR stage.

## 5. System Context

### 5.1 Primary users

- Business owner
- Finance manager
- Bookkeeper / accountant
- Operations lead
- Approver / executive reviewer
- Internal support / ops admin

### 5.2 Primary upstream data sources

- POS CSV/XLSX exports
- delivery platform exports
- spreadsheet summaries
- accounting handoff files
- branch close files
- later: direct API integrations

### 5.3 Primary outputs

- clean normalized transaction exports
- exception reports
- reconciliation summaries
- period-close summaries
- accountant handoff packs
- BIR-ready export packs
- audit trail exports

### 5.4 System context diagram

![Architecture overview](architecture_overview.png)


## 6. Logical Architecture

### 6.1 Major subsystems

#### A. Web Application
Responsibilities:

- authentication and session initiation
- user navigation across modules
- file upload initiation
- configuration screens
- exception review screens
- reconciliation dashboards
- period close workflow
- export download surfaces

#### B. API and Domain Layer
Responsibilities:

- tenancy enforcement
- RBAC authorization
- domain validation
- orchestration of jobs
- retrieval and mutation of domain entities
- audit logging
- export access control

#### C. Import Pipeline
Responsibilities:

- file registration
- checksum and metadata capture
- file storage
- parser selection
- row extraction
- mapping application
- staging record creation

#### D. Mapping Service
Responsibilities:

- deterministic field matching
- AI-assisted mapping suggestion
- sample-row inference
- mapping confidence scoring
- template reuse
- column parsing configuration

#### E. Validation Engine
Responsibilities:

- required-field checks
- type checks
- sequence checks
- duplicate detection
- branch/channel consistency checks
- configurable severity assignment
- creation of validation results and exceptions

#### F. Reconciliation Engine
Responsibilities:

- define comparison groups
- aggregate totals by branch/channel/period
- compare multiple source classes
- compute variances
- route discrepancies into exceptions or acceptable variance buckets

#### G. Exception Management
Responsibilities:

- issue lifecycle
- ownership / assignment
- low-risk fix recommendations
- note capture
- linked record review
- resolution and approval workflow

#### H. Period Close and Approval
Responsibilities:

- readiness checks
- close conditions
- approval state transitions
- locking behavior
- audit-safe finalization
- downstream export generation

#### I. Reporting and Export Service
Responsibilities:

- report composition
- export pack generation
- signed download links
- export versioning
- export audit entries

#### J. Audit and Activity Service
Responsibilities:

- immutable business activity history
- system event trail
- before/after value capture for sensitive changes
- user and system attribution

## 7. Core Request and Processing Flows

### 7.1 Import-to-exception flow

![Processing flow](processing_flow.png)


### 7.2 Reconciliation flow

1. User selects business, period, and reconciliation scope.
2. API creates a reconciliation run.
3. Worker gathers eligible normalized records.
4. Engine groups records by branch, channel, date, source class, and comparison rule.
5. Variances are computed.
6. Acceptable variances are marked as informational.
7. Material differences create or update exceptions.
8. Summary metrics are written back to the reconciliation run.
9. UI shows branch performance, open issues, and approval readiness.

### 7.3 Period close flow

1. System evaluates close preconditions.
2. If blocking conditions remain, close stays blocked.
3. If all blocking checks pass, the period enters **ready for review**.
4. Approver action moves state to **pending approver**, then **approved**.
5. Finalize action locks records and versions outputs.
6. Export pack generation runs asynchronously.
7. Audit log records finalization and output generation.

## 8. Domain Boundaries and Data Ownership

| Domain area | Owns | Notes |
|---|---|---|
| Identity & tenancy | businesses, users, memberships, roles | Must be globally consistent |
| Workspace setup | branches, channels, source definitions | Mostly configuration data |
| Imports | import batches, source files, parser metadata | Raw lineage begins here |
| Mapping | mapping templates, inferred mappings, parser options | High reuse value |
| Staging & normalization | normalized records, row lineage | Core transaction pipeline |
| Validation | rule results, validation events | Drives exception generation |
| Reconciliation | runs, comparisons, variance summaries | Cross-source logic |
| Exceptions | issue states, notes, assignments, approvals | Main operational workspace |
| Period close | close states, approval steps, locked periods | Governance boundary |
| Exports | output files, versions, download grants | Must stay reproducible |
| Audit | activity events, actor history | Should be append-only |

## 9. Data Architecture

### 9.1 Storage zones

LedgerBridge should separate data into clear storage zones:

1. **Raw zone**  
   Original uploaded files stored immutably in object storage.

2. **Parsed zone**  
   Row-level extracted content associated with import batch and original row number.

3. **Canonical zone**  
   Normalized records shaped into a stable internal schema.

4. **Operational zone**  
   Exceptions, reconciliation runs, close states, approvals, notes, exports.

5. **Audit zone**  
   Append-only event trail and sensitive change history.

### 9.2 Canonical transaction model

Minimum canonical fields for MVP:

| Field | Purpose |
|---|---|
| tenant_id | tenant isolation |
| reporting_period_id | period scoping |
| import_batch_id | lineage |
| source_file_id | lineage |
| source_row_number | raw row traceability |
| branch_id | operating location |
| channel_id | sales channel |
| source_type | POS / delivery / summary / accounting |
| transaction_date | time basis |
| invoice_number | sequence and duplication checks |
| customer_name | optional support field |
| tin | tax identity support field |
| gross_sales | numeric comparison base |
| discount_amount | variance explanation |
| vat_amount | compliance check input |
| net_sales | comparison base |
| payment_method | support analysis |
| status | active / void / refunded / adjusted |
| void_flag | explicit boolean |
| refund_flag | explicit boolean |
| currency | futureproofing |
| normalized_hash | dedupe support |
| created_at / updated_at | system timestamps |

### 9.3 Multi-tenancy strategy

**Recommendation:** shared PostgreSQL database with strict `tenant_id` partitioning.

Controls:

- all domain tables include `tenant_id`
- all repository queries require tenant scope
- admin endpoints explicitly separated
- signed file URLs scoped to tenant and role
- audit events include tenant_id and actor context

Later scale path:

- logical partitioning by tenant class
- read replicas
- eventually schema-per-tenant or database-per-tenant only if contractually required

### 9.4 Data retention

Recommended MVP policy:

- raw files: retain for configurable period, default 24 months
- normalized records: retain indefinitely until contractual/legal policy says otherwise
- exports: retain versioned output metadata and file references
- audit trail: append-only, retain for full account life unless policy override is needed

## 10. API Architecture

### 10.1 API style

Use a versioned JSON-over-HTTPS API:

- `/v1/...`
- resource-oriented endpoints
- consistent envelope for list responses
- idempotency keys for mutation endpoints that can be retried
- explicit pagination, filtering, sorting
- structured error objects

### 10.2 Authentication model

Recommended:

- managed auth provider issues session/JWT
- API validates token on each request
- backend loads membership + role + tenant context
- backend enforces authorization with policy layer

### 10.3 Example API groups

- auth / session
- businesses / memberships
- branches / channels
- imports / files / templates
- staging / normalized records
- validation results
- reconciliation runs
- exceptions
- period close
- reports / exports
- audit trail
- notifications

### 10.4 Synchronous vs asynchronous boundaries

**Synchronous:**

- sign in
- view screens
- create/update configuration
- start upload
- create reconciliation run request
- resolve exception metadata
- request export generation

**Asynchronous:**

- file parse
- AI mapping suggestion
- normalization
- validation
- reconciliation computation
- report generation
- export pack creation
- email notifications

## 11. Background Jobs and Eventing

### 11.1 Why jobs are central

This product is pipeline-heavy. Jobs are required to:

- keep UI responsive
- manage retries
- isolate long-running work
- recover from partial failures
- support progress indicators

### 11.2 Core job types

| Job | Trigger |
|---|---|
| file_parse_job | import batch created |
| mapping_inference_job | parser complete and template missing/partial |
| normalization_job | mapping confirmed |
| validation_job | normalization complete |
| reconciliation_job | reconciliation run requested |
| exception_suggestion_job | new exception or rule pack update |
| export_pack_job | export requested or period finalized |
| notification_job | important workflow state change |

### 11.3 Job design requirements

- idempotent execution
- retry with backoff
- dead-letter handling for terminal failures
- status persisted in database
- progress visibility to UI
- correlation IDs for tracing

## 12. Security Architecture

### 12.1 Core controls

- TLS for all client and service traffic
- encrypted storage at rest via managed services
- short-lived signed URLs for file access
- RBAC authorization across all tenant actions
- audit logs for sensitive actions
- secrets stored in platform secret manager
- least-privilege service credentials
- MFA path for admin roles

### 12.2 Sensitive data handling

Potentially sensitive fields include:

- TIN
- customer names
- invoices
- financial totals
- internal notes
- uploaded raw files

Controls:

- avoid sending whole raw files to LLM providers when not required
- prefer header names and sample values only for AI mapping
- store mapping prompts and outputs for auditability where feasible
- redact sensitive values in logs
- separate internal support tooling from production customer data access

### 12.3 Tenant isolation requirements

- no cross-tenant file reference
- no shared object keys without tenant scoping
- no background job executes without tenant context
- no exports generated without explicit tenant and period scope

### 12.4 Audit-critical actions

The following must always generate audit entries:

- login events
- user invite / role changes
- branch/channel configuration changes
- mapping template creation or edits
- manual record edits
- exception state changes
- approval actions
- period finalization
- export generation and downloads

## 13. AI-Assisted Mapping Architecture

### 13.1 AI role

AI is used only for:

- field mapping suggestions
- probable file type inference
- ambiguity explanation
- low-risk issue explanation in plain language

AI is **not** used to:

- finalize compliance decisions automatically
- silently rewrite financial data
- override validation rules
- close material exceptions autonomously

### 13.2 Processing pattern

1. Deterministic alias rules run first.
2. If confidence is insufficient, sample headers + limited row values are sent to the mapping model.
3. Model returns suggested field mapping with confidence and rationale.
4. User confirms or edits mapping.
5. Template is saved and reused.
6. Validation layer catches mismatches after mapping.

### 13.3 Privacy posture for AI

- minimize data sent to model
- avoid raw full-file transmission when possible
- tag all AI outputs with provider, model, prompt version, and timestamp
- keep AI suggestion provenance inspectable

## 14. Observability and Operations

### 14.1 Required telemetry

- structured logs for API, worker, job, and auth events
- distributed tracing for request-to-job chains
- metrics for throughput, latency, failure rates, queue depth, and tenant activity
- UI-visible processing state for imports and exports

### 14.2 High-value dashboards

- API latency and error rate
- worker queue depth and stuck jobs
- import success vs failure rate
- reconciliation processing time
- export generation time
- tenant activity
- exception volume by rule type

### 14.3 Alerting

Alert on:

- sustained API 5xx spikes
- failed imports above threshold
- dead-letter job count
- export failures
- auth anomalies
- storage failures
- database connection saturation

## 15. Reliability, Performance, and Scalability

### 15.1 MVP non-functional targets

| Category | Initial target |
|---|---|
| Availability | 99.5% monthly for customer-facing product |
| P95 API response | < 500 ms for standard reads |
| File upload acknowledgement | < 3 s to accepted state |
| Mapping suggestion turnaround | < 60 s typical |
| Validation turnaround | < 3 min for normal SMB file sizes |
| Export generation | < 2 min typical |
| Recovery objective (RTO) | 4 hours |
| Recovery point (RPO) | 15 minutes or managed service default |

### 15.2 Scale assumptions for MVP

Reasonable first scale target:

- 50–100 paying businesses
- 2–20 outlets each
- daily to monthly file uploads
- batch sizes in the low thousands to low hundreds of thousands of rows

This is comfortably within a managed modular-monolith architecture.

### 15.3 Scale-up path

When scale increases:

1. move heavy parsing to dedicated worker pool
2. partition largest operational tables by period or tenant
3. use read replicas for reporting-heavy workloads
4. move exports to dedicated compute jobs
5. separate reporting and operational databases if needed

## 16. Environments and Release Strategy

### 16.1 Environments

- local
- development
- staging
- production

### 16.2 Required differences

- production uses managed secrets only
- staging mirrors production schema and representative storage layout
- non-production uses scrubbed or synthetic data
- AI provider keys may differ by environment

### 16.3 CI/CD expectations

- lint + tests on every PR
- migration checks
- ephemeral preview environments where possible
- staged deploy to production
- rollback path for app and worker images
- feature flags for unfinished workflows

## 17. Risks and Mitigations

| Risk | Why it matters | Mitigation |
|---|---|---|
| Overbuilding for compliance before product-market fit | slows MVP and sales learning | keep wedge on reconciliation and readiness |
| Poor mapping quality | breaks trust immediately | deterministic rules + human approval + validation backstop |
| Weak tenant isolation | unacceptable SaaS risk | enforce tenant scope in every layer and test it |
| Job retries create duplicates | financial workflows cannot double-process | idempotency keys and state checks |
| Noisy exception engine | users stop trusting alerts | start with narrow rule packs and tune with pilots |
| UI state ambiguity | approval workflows become unsafe | explicit state machines in engineering spec |
| Vendor sprawl | operational burden | document clear MVP reference architecture and future consolidation path |

## 18. Open Architecture Decisions

These should be finalized before implementation lock:

1. final auth provider choice
2. final worker framework choice
3. direct CSV parsing strategy for very large files
4. whether object storage is fully under Supabase or external S3-compatible storage
5. export rendering method for PDF-ready packs, if needed after MVP
6. whether support/admin tooling lives inside main app or separate console

## 19. Recommended Next Step

Proceed with a **system design / engineering specification** that defines:

- entities
- state machines
- APIs
- permissions
- acceptance criteria
- test strategy
- MVP cut line

## Appendix A. Source Context

- **[A1]** BIR Revenue Regulations No. 11-2025: official PDF  
  https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2025.pdf

- **[A2]** BIR Revenue Regulations No. 26-2025: official PDF  
  https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf

- **[A3]** BIR RMO No. 24-2023: official PDF  
  https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023.pdf

## Appendix B. Architecture Positioning Summary

- Build **reconciliation first**
- Keep **invoice issuance out of MVP**
- Keep **AI assistive**
- Preserve **lineage and auditability**
- Prefer a **modular monolith with jobs**
