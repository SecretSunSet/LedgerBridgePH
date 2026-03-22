
# LedgerBridge PH  
## System Design / Engineering Specification  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay  

> **Document purpose**  
> This document translates the product direction into engineering-ready system behavior for MVP v1. It defines domain entities, workflows, API expectations, state transitions, permissions, validations, background jobs, acceptance criteria, and test expectations.

## 1. Scope

MVP v1 must support the full loop below for the first beachhead customer segment:

1. create business workspace
2. define branches and channels
3. upload source files
4. map source columns into canonical fields
5. normalize records
6. run validation
7. run reconciliation
8. work an exception queue
9. close a reporting period
10. export clean outputs with audit trail

### 1.1 In-scope for MVP

- web application only
- manual upload of CSV/XLSX source files
- saved mapping templates
- AI-assisted mapping suggestions
- internal rule-based validation
- reconciliation runs with variance summaries
- exception queue and resolution states
- approval-aware period close
- export packs
- activity and audit logs
- role-based permissions

### 1.2 Out-of-scope for MVP

- native mobile app
- marketplace/POS direct integrations
- full invoicing engine
- BIR accreditation workflow
- generalized rules builder for customers
- full accounting ledger
- payment collection
- customer self-serve billing portal

## 2. Primary Personas and Roles

| Role | Typical user | Main goals |
|---|---|---|
| Tenant Admin | founder / finance owner | configure workspace, manage users, approve close |
| Finance Manager | lead operator | review imports, run reconciliation, resolve issues |
| Bookkeeper | daily operator | upload files, review validation, work exceptions |
| Approver | owner / finance director | approve period close and sensitive resolutions |
| Viewer | operations / auditor | review reports and status without mutation rights |
| Support Admin (internal) | LedgerBridge staff | support operations under strict access controls |

## 3. Product Modules

1. Identity and tenancy
2. Workspace setup
3. Branches and channels
4. Imports
5. Mapping templates
6. Normalization
7. Validation
8. Reconciliation
9. Exceptions
10. Period close
11. Reports and exports
12. Audit trail
13. Notifications

## 4. Domain Model

### 4.1 Core entities

| Entity | Description | Key fields |
|---|---|---|
| Business | tenant root | id, name, tin, address, timezone, currency, status |
| User | authenticated person | id, email, name, status |
| Membership | user-to-business link | id, business_id, user_id, role |
| Branch | physical location or reporting unit | id, business_id, code, name, region, status |
| Channel | sales channel | id, business_id, name, type, status |
| SourceDefinition | expected source type | id, business_id, kind, branch_id?, channel_id? |
| ReportingPeriod | business-defined period | id, business_id, label, start_date, end_date, close_state |
| SourceFile | uploaded binary | id, business_id, storage_key, filename, checksum, mime_type |
| ImportBatch | one logical upload process | id, business_id, source_file_id, period_id, source_type, state |
| ParsedRow | extracted raw row | id, import_batch_id, row_number, row_json |
| MappingTemplate | reusable mapping config | id, business_id, source_type, template_name, version, state |
| MappingDecision | resolved field mapping | id, template_id, source_column, canonical_field, confidence |
| NormalizedRecord | canonical record | id, business_id, import_batch_id, period_id, branch_id, channel_id, ... |
| ValidationResult | rule execution output | id, record_id?, batch_id?, rule_code, severity, result |
| ReconciliationRun | execution context for comparison | id, business_id, period_id, state, summary_json |
| ReconciliationItem | grouped variance row | id, reconciliation_run_id, branch_id, metric, expected_value, actual_value, variance |
| ExceptionIssue | actionable problem | id, business_id, issue_type, severity, state, owner_id? |
| ExceptionLink | connects issues to records/items | id, issue_id, target_type, target_id |
| Note | user/system commentary | id, business_id, parent_type, parent_id, author_id, body |
| ApprovalStep | approval record | id, business_id, parent_type, parent_id, approver_id, state |
| ExportPack | generated output bundle | id, business_id, period_id, type, state, storage_key |
| AuditEvent | immutable event trail | id, business_id, actor_id?, event_type, object_type, object_id, metadata |

### 4.2 High-value entity rules

- every business-scoped entity carries `business_id`
- `ImportBatch` always references one `SourceFile`
- `NormalizedRecord` must be traceable to `ImportBatch` and source row
- `ExceptionIssue` may link to many affected records/items
- `ReportingPeriod` is the governance boundary for reconciliation and close
- `AuditEvent` is append-only

## 5. State Machines

### 5.1 ImportBatch state machine

States:

- `created`
- `uploaded`
- `parsing`
- `parsed`
- `mapping_required`
- `mapping_confirmed`
- `normalizing`
- `normalized`
- `validating`
- `validated`
- `failed`
- `archived`

Transitions:

- `created -> uploaded`
- `uploaded -> parsing`
- `parsing -> parsed | failed`
- `parsed -> mapping_required | mapping_confirmed`
- `mapping_required -> mapping_confirmed`
- `mapping_confirmed -> normalizing`
- `normalizing -> normalized | failed`
- `normalized -> validating`
- `validating -> validated | failed`

Acceptance notes:

- user can retry from parse or mapping-confirmed stage depending on failure type
- batch cannot move forward without a reporting period and source type
- immutable status history is stored

### 5.2 MappingTemplate state machine

States:

- `draft`
- `active`
- `superseded`
- `archived`

Rules:

- only one active version per template family
- activating a new version supersedes the old one
- archived templates are not auto-applied

### 5.3 ExceptionIssue state machine

States:

- `open`
- `in_review`
- `resolved`
- `approved_exception`
- `ignored`
- `reopened`

Transitions:

- `open -> in_review`
- `open -> resolved`
- `open -> ignored`
- `in_review -> resolved | ignored | reopened`
- `resolved -> approved_exception | reopened`
- `approved_exception -> reopened`
- `ignored -> reopened`

Rules:

- ignored issues require a reason
- approval is required for configured issue classes
- reopening must generate an audit event

### 5.4 ReconciliationRun state machine

States:

- `draft`
- `queued`
- `running`
- `completed`
- `failed`
- `submitted_for_approval`
- `approved`
- `reopened`

Rules:

- completed run may still contain unresolved issues
- approval is allowed only if rule-defined thresholds are met
- reopening an approved run must create a new run version or explicit override trail

### 5.5 ReportingPeriod close state machine

States:

- `open`
- `ready_for_review`
- `pending_approver`
- `approved`
- `locked`
- `reopened`

Rules:

- only one active close state per period
- `approved -> locked` happens only after finalization job completes
- reopening a locked period requires privileged override and audit note

## 6. Functional Requirements by Module

## 6.1 Identity and tenancy

Requirements:

- user signs in securely
- user may belong to multiple businesses
- user selects business context when required
- backend resolves effective role per request

Acceptance criteria:

- unauthorized access to another business returns 403/404 equivalent
- inactive memberships cannot mutate data
- support admin access requires explicit support mode and audit trace

## 6.2 Workspace setup

Requirements:

- create business profile
- set tax identity basics
- set timezone, currency, fiscal settings
- invite first teammate(s)

Acceptance criteria:

- tenant admin can save partial setup as draft
- required setup fields enforced before first import
- setup completion recorded in activity log

## 6.3 Branches and channels

Requirements:

- create, update, archive branches
- create, update, archive channels
- optionally tag source definitions to branch/channel
- show branch health summary

Acceptance criteria:

- branch code uniqueness enforced per business
- inactive branches cannot be selected for new imports unless explicitly overridden
- branch and channel changes appear in audit log

## 6.4 Imports

Requirements:

- upload CSV/XLSX
- assign reporting period
- assign source type
- associate branch/channel where relevant
- show batch history
- show processing progress
- retry failed processing where safe

Acceptance criteria:

- file metadata captured before processing
- duplicate upload detection based on checksum is supported
- user can view batch status without page refresh dependency
- failed batch surfaces human-readable error summary

## 6.5 Mapping templates

Requirements:

- infer probable mappings
- display source column samples
- allow manual mapping edits
- persist reusable template
- show confidence and ambiguity

Acceptance criteria:

- user approval required before mapping is applied when confidence below threshold
- saved template can be reused on subsequent uploads
- template edits are versioned
- mapping decisions store source column, canonical field, parser config, and confidence

## 6.6 Normalization

Requirements:

- convert parsed rows into canonical records
- apply parsing rules for dates, decimals, currencies, booleans
- preserve source row reference

Acceptance criteria:

- normalized record stores source lineage
- failed row normalization is captured with reason
- normalization is deterministic for same input/template version

## 6.7 Validation

Requirements:

- run rule packs against normalized records and batch summaries
- classify results by severity
- generate actionable issues for blocking/warning cases
- support informational findings

Initial rule families:

- missing required field
- duplicate invoice number
- invalid TIN format
- invalid amount type
- missing branch/channel
- unexpected status value
- broken invoice sequence
- negative or impossible totals
- tax-rate mismatch
- batch consistency mismatch

Acceptance criteria:

- every validation result records rule code and version
- blocking results are visible in batch and exception views
- same rule on same target should deduplicate or version correctly

## 6.8 Reconciliation

Requirements:

- create reconciliation runs by period and scope
- compare multiple source classes
- aggregate totals by branch, channel, and source
- compute variances
- surface material discrepancies

Initial reconciliation comparisons:

- POS vs branch summary
- POS vs delivery export
- branch totals vs consolidated totals
- normalized invoice totals vs accounting handoff

Acceptance criteria:

- run summary includes matched totals, unresolved variance, affected branches, and thresholds
- reconciliation results are reproducible for the same inputs and rule versions
- material variance can create or update exception issues

## 6.9 Exceptions

Requirements:

- list issues with filtering
- show linked evidence
- assign issue owner
- add notes
- ignore with reason
- resolve and approve based on policy
- show recommended low-risk fixes

Acceptance criteria:

- issue cards expose source context, severity, and next action
- ignored issues require note and actor identity
- approval-required issue classes cannot silently close
- reopening preserves full issue history

## 6.10 Period close

Requirements:

- evaluate readiness conditions
- show close conditions
- support review and approval steps
- lock period after finalization
- create export pack

Close conditions in MVP:

- required uploads present
- no unresolved blocking issues
- variance below threshold
- required approval(s) completed

Acceptance criteria:

- system clearly shows why close is blocked
- finalization creates a lock event
- locked period becomes read-only except privileged override path

## 6.11 Reports and exports

Requirements:

- generate summary reports
- generate detailed exception export
- generate reconciliation summary export
- generate accountant handoff pack
- generate BIR-ready export pack template

Acceptance criteria:

- export request is asynchronous
- export files are versioned and downloadable with access control
- exported pack records which inputs, rule versions, and time of generation were used

## 6.12 Audit trail

Requirements:

- capture meaningful business events
- show user-visible recent activity
- support full audit export

Acceptance criteria:

- every sensitive mutation creates audit event
- audit export is filterable by object, actor, period, date
- audit record is append-only at the application layer

## 7. Permissions Model

### 7.1 Role matrix (MVP)

| Action | Tenant Admin | Finance Manager | Bookkeeper | Approver | Viewer |
|---|---:|---:|---:|---:|---:|
| Manage users | Y | N | N | N | N |
| Edit business settings | Y | N | N | N | N |
| Manage branches/channels | Y | Y | N | N | N |
| Upload files | Y | Y | Y | N | N |
| Confirm mappings | Y | Y | Y | N | N |
| Resolve issues | Y | Y | Y | N | N |
| Approve exceptions | Y | Y* | N | Y | N |
| Start reconciliation | Y | Y | Y | N | N |
| Submit for approval | Y | Y | N | N | N |
| Approve period close | Y | N | N | Y | N |
| Download exports | Y | Y | Y | Y | Y** |

Notes:

- `Y*` only for configured issue classes if allowed by tenant policy
- `Y**` only for reports the viewer is permitted to access

### 7.2 Support admin rules

Support access must:

- be disabled by default
- require explicit support mode
- capture actor identity and justification
- optionally require customer authorization for sensitive access

## 8. API Design

### 8.1 Conventions

- JSON request/response
- ISO 8601 timestamps
- UUIDs for primary identifiers
- cursor or page-based pagination
- consistent error object:
  - code
  - message
  - details
  - request_id

### 8.2 Endpoint groups

#### Business and setup

- `GET /v1/businesses`
- `POST /v1/businesses`
- `GET /v1/businesses/{id}`
- `PATCH /v1/businesses/{id}`

#### Membership and users

- `GET /v1/businesses/{id}/members`
- `POST /v1/businesses/{id}/invites`
- `PATCH /v1/memberships/{id}`

#### Branches and channels

- `GET /v1/branches`
- `POST /v1/branches`
- `PATCH /v1/branches/{id}`
- `GET /v1/channels`
- `POST /v1/channels`
- `PATCH /v1/channels/{id}`

#### Imports

- `POST /v1/imports`
- `GET /v1/imports`
- `GET /v1/imports/{id}`
- `POST /v1/imports/{id}/confirm-mapping`
- `POST /v1/imports/{id}/retry`

#### Mapping templates

- `GET /v1/mapping-templates`
- `POST /v1/mapping-templates`
- `PATCH /v1/mapping-templates/{id}`
- `POST /v1/mapping-templates/{id}/activate`

#### Validation and reconciliation

- `GET /v1/validation-results`
- `POST /v1/reconciliation-runs`
- `GET /v1/reconciliation-runs/{id}`
- `POST /v1/reconciliation-runs/{id}/rerun`
- `POST /v1/reconciliation-runs/{id}/submit`

#### Exceptions

- `GET /v1/exceptions`
- `GET /v1/exceptions/{id}`
- `PATCH /v1/exceptions/{id}`
- `POST /v1/exceptions/{id}/notes`
- `POST /v1/exceptions/{id}/approve`
- `POST /v1/exceptions/{id}/reopen`

#### Period close

- `GET /v1/reporting-periods`
- `GET /v1/reporting-periods/{id}`
- `POST /v1/reporting-periods/{id}/evaluate-close`
- `POST /v1/reporting-periods/{id}/submit-close`
- `POST /v1/reporting-periods/{id}/approve-close`
- `POST /v1/reporting-periods/{id}/finalize`

#### Exports and audit

- `POST /v1/exports`
- `GET /v1/exports`
- `GET /v1/audit-events`

### 8.3 Webhook/event considerations for later

Reserved for post-MVP:

- import completed
- reconciliation completed
- period close finalized
- exception SLA breached

## 9. Background Job Specification

### 9.1 Job payload minimums

Every job payload should include:

- `job_id`
- `business_id`
- `actor_id` if user-triggered
- `correlation_id`
- `target_id`
- `target_type`
- `attempt_number`

### 9.2 Idempotency rules

- re-running parse on same immutable batch should not create duplicate `SourceFile`
- normalization rerun should upsert or version derived records safely
- export generation for same config can create versioned output but must not overwrite silently

### 9.3 Failure handling

- transient failure => retry with backoff
- repeated failure => `failed` state + operator-visible message
- terminal validation/config error => no auto retry

## 10. AI-Assisted Mapping Specification

### 10.1 Input payload for AI

Preferred minimum payload:

- source column names
- 3–10 sanitized sample values per column
- candidate canonical field list
- business source type context

### 10.2 Output payload from AI

Required fields:

- source column
- suggested canonical field
- confidence score
- short rationale
- ambiguity flags
- parser hints (date / numeric / boolean)

### 10.3 Acceptance criteria

- suggestions are never auto-committed without policy allowance
- all AI suggestions are reviewable
- fallback path exists if AI provider unavailable
- deterministic alias matching always runs before AI call

## 11. Validation and Rules Engine Design

### 11.1 MVP rule strategy

Use internally versioned rule packs stored in code plus metadata tables.

Each rule has:

- `rule_code`
- `name`
- `version`
- `scope` (record / batch / reconciliation / close)
- `severity`
- `enabled`
- `message_template`

### 11.2 Why not a no-code rules builder yet

Too early.  
It introduces:

- higher testing complexity
- harder support burden
- rule-debugging risk
- ambiguous accountability

Start with curated internal rule packs and operational tuning.

## 12. Frontend Engineering Notes

### 12.1 Application structure

Recommended route groups:

- auth
- setup
- imports
- exceptions
- reconciliation
- period-close
- reports
- settings

### 12.2 State management

Recommended split:

- server state via query library
- local UI state per page/component
- form state for mapping/setup/edit flows
- no premature global client store for everything

### 12.3 Required UI states

Each page must define:

- loading
- empty
- partial success
- blocking error
- permission denied
- archived/locked when relevant

This is mandatory because workflow clarity matters more than visual polish.

## 13. Database Design Notes

### 13.1 Table families

- identity tables
- configuration tables
- import pipeline tables
- canonical data tables
- workflow tables
- export tables
- audit tables

### 13.2 Suggested indexes

- `(business_id, created_at)` on most operational tables
- `(business_id, state)` on queues
- `(business_id, reporting_period_id)` on period-bound entities
- `(business_id, invoice_number)` where appropriate
- `(import_batch_id, row_number)` for lineage
- JSONB indexes only where justified

### 13.3 Soft delete vs archive

Use:

- **archive flags** for business-visible records such as branches/templates
- **no soft delete** for audit-critical workflow records
- explicit status transitions instead of silent deletion

## 14. Non-Functional Requirements

### 14.1 Security

- all traffic over TLS
- sensitive values redacted in logs
- RBAC enforced server-side
- signed downloads only
- audit log for privileged actions

### 14.2 Performance

- page list views should paginate predictably
- upload start should respond quickly
- queue-heavy pages should show progress

### 14.3 Reliability

- worker crash should not corrupt pipeline state
- export generation must be resumable or safely retryable
- close finalization must be transactional in behavior

### 14.4 Maintainability

- typed contracts between frontend and backend
- module boundaries in code
- migrations version-controlled
- feature flags for incomplete features

## 15. Acceptance Criteria Summary by Epic

| Epic | Done when |
|---|---|
| Workspace setup | a new tenant can be created and configured to first import readiness |
| Imports & mapping | a user can upload a real CSV/XLSX, confirm mapping, and create normalized records |
| Validation | system produces meaningful blocking/warning findings on realistic bad data |
| Reconciliation | user can compute variance by branch/channel/period |
| Exceptions | user can review, resolve, ignore with reason, and reopen issues |
| Period close | user can see close readiness and finalize only when allowed |
| Exports | user can request and download reproducible summary/export packs |
| Audit | sensitive actions are visible in activity history and full audit view |

## 16. Test Strategy

### 16.1 Test layers

- unit tests for rules, parsers, mappers
- integration tests for API + database behavior
- worker tests for async jobs
- contract tests for API payloads
- end-to-end tests for critical user journeys
- permission tests across roles and tenants

### 16.2 Must-test journeys

1. first tenant setup
2. upload file with known template
3. upload file requiring mapping review
4. duplicate invoice detection
5. tax-rate mismatch exception
6. reconciliation with branch variance
7. blocked period close
8. approved close and locked period
9. export generation and download
10. tenant isolation failure attempts

### 16.3 Test data strategy

Maintain:

- synthetic F&B sample datasets
- invalid-data fixtures
- edge-case invoice sequences
- cross-branch variance fixtures
- locked-period fixtures

## 17. Observability Requirements

- every request gets request ID
- every job gets correlation ID
- state transitions logged with structured metadata
- admin-visible batch timeline for import pipeline
- exception lifecycle changes visible in activity feed

## 18. MVP Cut Line

If schedule pressure appears, keep these and cut everything else:

- business setup
- branches/channels
- imports
- mapping templates
- normalization
- core validation rules
- reconciliation summary
- exception queue
- period close readiness
- export packs
- audit trail

Can defer if needed:

- advanced charts
- AI explanations beyond mapping
- rich notifications
- multi-step custom approval chains
- direct third-party integrations
- bulk admin tools

## 19. Engineering Risks

| Risk | Impact | Mitigation |
|---|---|---|
| unclear workflow states | bad UX and unsafe approvals | define state machines up front |
| parsing edge cases | onboarding failure | fixture library + parser tests |
| too many validation rules too early | noisy system | start with small high-value rule pack |
| poor audit design | trust failure | append-only event model from start |
| backend/frontend drift | slow dev | shared typed contracts or generated schemas |

## 20. Definition of Done for MVP

MVP v1 is done when:

1. one pilot F&B tenant can onboard without manual database edits
2. real customer files can be uploaded and mapped successfully
3. validation and reconciliation produce believable issue lists
4. users can resolve issues and see audit history
5. a period can be closed with explicit approval and lock behavior
6. export packs can be generated and downloaded
7. production monitoring and backups are in place
