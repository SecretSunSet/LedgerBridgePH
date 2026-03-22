# LedgerBridge PH  
## Implementation Backlog  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay

> **Purpose**  
> This backlog converts the roadmap, architecture, and system design into buildable work. It is organized by epic and release phase. Every item has a clear owner profile, dependency note, and acceptance criteria.

## 1. Planning Assumptions

- MVP target: first pilot-ready release for multi-branch F&B operators
- stack: Next.js + FastAPI + PostgreSQL + Redis + object storage
- delivery style: 8 two-week sprints over 16 weeks
- team assumption: founder/product, one full-stack engineer, one backend/data engineer, part-time designer, part-time QA

## 2. Priority Legend

- **P0** = required for pilot
- **P1** = strong MVP value, can slip only if needed
- **P2** = post-pilot or stretch

## 3. Epic Overview

| Epic | Name | Priority | Target sprint |
|---|---|---|---|
| EP-01 | Platform foundation | P0 | 1 |
| EP-02 | Identity, tenancy, and RBAC | P0 | 1-2 |
| EP-03 | Workspace setup | P0 | 2 |
| EP-04 | Branches and channels | P0 | 2 |
| EP-05 | File upload and import pipeline | P0 | 3-4 |
| EP-06 | Mapping engine and templates | P0 | 4-5 |
| EP-07 | Normalization and validation | P0 | 5-6 |
| EP-08 | Reconciliation engine | P0 | 6-7 |
| EP-09 | Exceptions queue and issue actions | P0 | 7 |
| EP-10 | Period close and approvals | P0 | 7-8 |
| EP-11 | Exports and audit trail | P0 | 8 |
| EP-12 | Observability, security, and hardening | P0 | 1-8 |

## 4. Sprint Map

### Sprint 1
- repo bootstrap
- environments
- CI
- auth wiring
- initial schema and migrations

### Sprint 2
- business creation
- memberships
- workspace setup
- branches/channels CRUD
- app shell

### Sprint 3
- upload initiation/completion
- file storage
- import batch model
- parser scaffolding

### Sprint 4
- CSV/XLSX parsing
- batch history
- retry flow
- parsed row persistence
- first realistic sample file success

### Sprint 5
- mapping suggestions
- mapping confirmation
- template save/activate
- normalization pipeline

### Sprint 6
- validation rule pack v1
- validation results UI/API
- reconciliation run v1
- branch variance summaries

### Sprint 7
- issue creation from validation/recon
- issue queue UI/API
- issue actions and notes
- approval scaffolding

### Sprint 8
- period close
- exports
- audit views
- hardening
- pilot checklist

## 5. Detailed Backlog

## EP-01 Platform Foundation

### LB-001 Create repository structure
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** none
- **Description:** Set up monorepo or clearly coordinated frontend/backend repositories.
- **Acceptance criteria:**
  - frontend app boots locally
  - backend app boots locally
  - shared docs folder exists
  - standard README includes local startup steps

### LB-002 Configure environment management
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** LB-001
- **Acceptance criteria:**
  - `.env.example` exists for each service
  - secrets are not committed
  - local, staging, and production variables are documented

### LB-003 Set up CI pipeline
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** LB-001
- **Acceptance criteria:**
  - lint runs on pull request
  - tests run on pull request
  - build validation runs for frontend and backend

### LB-004 Set up code quality tooling
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** LB-001
- **Acceptance criteria:**
  - formatter configured
  - linting configured
  - import ordering and type checks enabled

### LB-005 Define branching and release workflow
- **Priority:** P1
- **Owner:** founder + engineering
- **Depends on:** LB-001
- **Acceptance criteria:**
  - release branch strategy documented
  - rollback approach documented
  - hotfix path documented

### LB-006 Provision managed PostgreSQL, Redis, and object storage
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** LB-002
- **Acceptance criteria:**
  - staging services provisioned
  - connectivity from local dev confirmed
  - secrets stored in deployment platform

### LB-007 Create migration framework
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-006
- **Acceptance criteria:**
  - migration tool initialized
  - first empty migration can run end to end
  - schema version visible in staging

### LB-008 Add request ID and structured logging middleware
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-001
- **Acceptance criteria:**
  - every request has request ID
  - logs include request ID
  - error logs include path and actor when available

### LB-009 Set up error monitoring
- **Priority:** P0
- **Owner:** engineering
- **Depends on:** LB-003
- **Acceptance criteria:**
  - frontend and backend errors visible in Sentry
  - release tags attached to errors

### LB-010 Create seed data framework
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - demo workspace seed loads
  - sample branches/channels are created
  - script can reset local data safely

## EP-02 Identity, Tenancy, and RBAC

### LB-011 Integrate managed authentication provider
- **Priority:** P0
- **Owner:** full-stack
- **Depends on:** LB-001
- **Acceptance criteria:**
  - sign in and sign out work
  - protected routes redirect correctly
  - backend can resolve authenticated subject

### LB-012 Create local user profile sync
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-011
- **Acceptance criteria:**
  - first login creates `app_users` row
  - subsequent logins update profile metadata

### LB-013 Create businesses table migration
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - migration applied in staging
  - CRUD model exists
  - audit event emitted on create/update

### LB-014 Create memberships and roles
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - membership model exists
  - one user may belong to multiple businesses
  - role stored and enforced

### LB-015 Implement authorization helpers
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-014
- **Acceptance criteria:**
  - business scope verified on each protected endpoint
  - unauthorized cross-tenant access is blocked in tests

### LB-016 Build current user/session API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-014
- **Acceptance criteria:**
  - `/v1/me` returns current user
  - memberships are returned for UI shell

### LB-017 Define permission matrix
- **Priority:** P0
- **Owner:** founder + backend
- **Depends on:** LB-014
- **Acceptance criteria:**
  - matrix documented by module/action
  - reflected in route guards and service checks

### LB-018 Add support access session model
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-015
- **Acceptance criteria:**
  - support access requires explicit start
  - support actions are logged distinctly

## EP-03 Workspace Setup

### LB-019 Build create-business UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - legal name, TIN, locale, timezone, cadence can be entered
  - form validation exists
  - successful submit lands in workspace shell

### LB-020 Build create-business API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - idempotent create supported
  - tenant admin membership created automatically

### LB-021 Implement business update API
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - updates limited to authorized roles
  - audit event emitted

### LB-022 Create reporting period model and migration
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - reporting period can be created
  - overlap validation exists
  - close state defaults to `open`

### LB-023 Build reporting period UI basics
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-022
- **Acceptance criteria:**
  - list of periods shown
  - create period modal/form works

## EP-04 Branches and Channels

### LB-024 Create branches table migration and model
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - business-scoped unique code constraint exists
  - status values supported

### LB-025 Create channels table migration and model
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-013
- **Acceptance criteria:**
  - channel CRUD supported
  - status values supported

### LB-026 Build branches list/create/update API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-024
- **Acceptance criteria:**
  - list returns scoped branches
  - create/update paths validated
  - archived branches excluded by default

### LB-027 Build channels list/create/update API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-025
- **Acceptance criteria:**
  - channel endpoints functional
  - branch associations optional

### LB-028 Build branches screen
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-026, LB-027
- **Acceptance criteria:**
  - list branches
  - add branch
  - toggle active/inactive
  - show active channels

### LB-029 Build channels management screen
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-027
- **Acceptance criteria:**
  - create/edit channels
  - filter by active state

### LB-030 Add branch health summary placeholders
- **Priority:** P1
- **Owner:** backend + frontend
- **Depends on:** LB-028
- **Acceptance criteria:**
  - screen can show health, exceptions, last sync placeholders
  - no fake data in production mode

## EP-05 File Upload and Import Pipeline

### LB-031 Create source files, import batches, batch history migrations
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007, LB-022
- **Acceptance criteria:**
  - tables created
  - state history table created

### LB-032 Build upload initiation endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-031, LB-006
- **Acceptance criteria:**
  - returns signed upload target
  - validates filename, content type, size metadata

### LB-033 Build upload completion endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-032
- **Acceptance criteria:**
  - source file row created
  - import batch row created
  - job queued for parsing

### LB-034 Build import batch list/details API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-031
- **Acceptance criteria:**
  - list supports filters
  - detail returns state and summaries

### LB-035 Build import center UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-032, LB-034
- **Acceptance criteria:**
  - initiate upload from UI
  - see batch history
  - see processing and failed states

### LB-036 Implement checksum and duplicate detection
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-033
- **Acceptance criteria:**
  - repeated identical files are flagged
  - idempotent completion prevents duplicate batch creation

### LB-037 Create parser abstraction
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-031
- **Acceptance criteria:**
  - parser interface supports CSV and XLSX
  - parser outputs normalized row arrays for staging

### LB-038 Persist parsed rows
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-037
- **Acceptance criteria:**
  - row JSON stored with row number and row hash
  - import batch state transitions to `parsed` or `mapping_required`

### LB-039 Build parse failure handling
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-037
- **Acceptance criteria:**
  - parse errors are visible in batch detail
  - failure reason is stored
  - no partial batch advances without explicit retry

### LB-040 Build batch retry endpoint
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-039
- **Acceptance criteria:**
  - retry path allowed only from valid states
  - state history recorded

## EP-06 Mapping Engine and Templates

### LB-041 Create mapping template tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - template families, versions, and decisions persisted

### LB-042 Implement deterministic mapping rules
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-041, LB-038
- **Acceptance criteria:**
  - exact alias matching works for known headers
  - confidence score provided

### LB-043 Implement AI-assisted mapping suggestion service
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-042
- **Acceptance criteria:**
  - returns canonical suggestions and confidence
  - suggestions identify source as `ai_suggestion`
  - failures degrade gracefully to deterministic suggestions only

### LB-044 Build mapping suggestions endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-042, LB-043
- **Acceptance criteria:**
  - suggestions are returned per source column
  - endpoint blocked if batch not in mapping stage

### LB-045 Build mapping review UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-044
- **Acceptance criteria:**
  - user can see source column, suggested field, confidence
  - user can edit mapping before confirmation

### LB-046 Build mapping confirmation endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-041, LB-044
- **Acceptance criteria:**
  - decisions persisted
  - batch transitions to `mapping_confirmed`

### LB-047 Add save-as-template flow
- **Priority:** P1
- **Owner:** full-stack
- **Depends on:** LB-046
- **Acceptance criteria:**
  - confirmed mapping can be saved as template
  - template can be reused on next matching source

### LB-048 Build template list and activation flow
- **Priority:** P1
- **Owner:** full-stack
- **Depends on:** LB-047
- **Acceptance criteria:**
  - user can list templates
  - one active version can be selected

## EP-07 Normalization and Validation

### LB-049 Create normalized records table
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - table and indexes created
  - lineage fields required

### LB-050 Implement normalization pipeline
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-046, LB-049
- **Acceptance criteria:**
  - parsed rows become canonical records
  - branch/channel resolution applied
  - source row lineage preserved

### LB-051 Add normalized row idempotency hash
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-050
- **Acceptance criteria:**
  - retries do not create duplicate normalized rows

### LB-052 Create rule_runs and validation_results tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - validation outputs have run context

### LB-053 Implement validation rule pack v1
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-050, LB-052
- **Acceptance criteria:**
  - missing required field rule
  - duplicate document number rule
  - invalid TIN format rule
  - negative amount rule
  - sequence gap rule
  - branch mismatch rule

### LB-054 Queue validation after normalization
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-053
- **Acceptance criteria:**
  - validation job starts automatically after normalization success
  - batch moves to `validated` when complete

### LB-055 Build validation results list API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-053
- **Acceptance criteria:**
  - list filtered by severity, period, batch
  - record linkage available

### LB-056 Build validation summary in import detail
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-055
- **Acceptance criteria:**
  - validation counts visible
  - blocking/warning totals shown

## EP-08 Reconciliation Engine

### LB-057 Create reconciliation tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - run and item tables exist
  - item-link table exists

### LB-058 Implement reconciliation rule set v1
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-050, LB-057
- **Acceptance criteria:**
  - compare expected vs actual per branch
  - calculate variance amount
  - calculate variance percent
  - assign severity

### LB-059 Build reconciliation creation endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-058
- **Acceptance criteria:**
  - run queued asynchronously
  - run summary persisted

### LB-060 Build reconciliation detail endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-058
- **Acceptance criteria:**
  - summary plus branch items returned
  - status and gating information included

### LB-061 Build reconciliation workspace UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-060
- **Acceptance criteria:**
  - total variance shown
  - matched/unresolved counts shown
  - branch performance table shown
  - variance trend placeholder or actual chart shown

### LB-062 Add reconciliation approval gating logic
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-058
- **Acceptance criteria:**
  - submit blocked below threshold
  - explanatory reasons returned

## EP-09 Exceptions Queue and Issue Actions

### LB-063 Create issue, issue link, issue action, and note tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - issue state and severity model created
  - immutable action log exists

### LB-064 Implement issue generation from validation failures
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-053, LB-063
- **Acceptance criteria:**
  - blocking and warning results can create issues
  - issue links point to affected records/results

### LB-065 Implement issue generation from reconciliation items
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-058, LB-063
- **Acceptance criteria:**
  - unresolved recon items can create issues

### LB-066 Build issue list/detail API
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-064, LB-065
- **Acceptance criteria:**
  - filters by state, severity, branch, source, period supported
  - detail shows linked objects

### LB-067 Build issue action endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-063, LB-066
- **Acceptance criteria:**
  - assign/review/resolve/ignore/reopen supported
  - ignored requires reason
  - audit event recorded

### LB-068 Build notes API
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-063
- **Acceptance criteria:**
  - notes can be added and listed for issues

### LB-069 Build exceptions queue UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-066, LB-067
- **Acceptance criteria:**
  - list open/resolved states
  - filters work
  - next action buttons work
  - issue focus panel shows summary metrics

### LB-070 Build issue detail drawer/modal
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-066, LB-068
- **Acceptance criteria:**
  - view linked records
  - add internal note
  - apply action

## EP-10 Period Close and Approvals

### LB-071 Create approvals and close checks tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - approval steps persisted
  - close checks persisted

### LB-072 Implement period close evaluation service
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-053, LB-058, LB-071
- **Acceptance criteria:**
  - required upload check
  - no blocking issues check
  - variance threshold check
  - approval pending check

### LB-073 Build close status endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-072
- **Acceptance criteria:**
  - endpoint returns checks, current state, approvals pending

### LB-074 Build submit-close endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-072
- **Acceptance criteria:**
  - blocked state returns reasons
  - eligible periods move to `pending_approver` or `closed`
  - audit event recorded

### LB-075 Build approval decision endpoint
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-071
- **Acceptance criteria:**
  - approver can approve/reject
  - state transitions update parent object when complete

### LB-076 Build period close UI
- **Priority:** P0
- **Owner:** frontend
- **Depends on:** LB-073, LB-074, LB-075
- **Acceptance criteria:**
  - state strip visible
  - close conditions visible
  - action-required banner shown when blocked
  - audit trail list visible

## EP-11 Exports and Audit Trail

### LB-077 Create export packs and audit events tables
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-007
- **Acceptance criteria:**
  - export and audit storage created
  - audit event model supports metadata JSON

### LB-078 Implement audit event emitter helpers
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-077
- **Acceptance criteria:**
  - business config changes logged
  - issue actions logged
  - approval decisions logged
  - close events logged

### LB-079 Implement export generation service
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-050, LB-058, LB-077
- **Acceptance criteria:**
  - clean transactions export
  - reconciliation summary export
  - exception log export
  - accountant pack export

### LB-080 Build export request/list endpoints
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-079
- **Acceptance criteria:**
  - export job queued
  - status retrievable
  - ready exports return download metadata

### LB-081 Build exports UI
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-080
- **Acceptance criteria:**
  - request export from period context
  - see export states

### LB-082 Build audit event list endpoint
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-078
- **Acceptance criteria:**
  - list filtered by actor/event/object/date
  - cursor pagination works

### LB-083 Build audit trail UI basics
- **Priority:** P1
- **Owner:** frontend
- **Depends on:** LB-082
- **Acceptance criteria:**
  - event list visible
  - can filter by event type and time range

## EP-12 Observability, Security, and Hardening

### LB-084 Implement worker job tracking
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-006
- **Acceptance criteria:**
  - queued/running/completed/failed visible in `job_runs`

### LB-085 Add object storage antivirus or file sanity checks
- **Priority:** P1
- **Owner:** engineering
- **Depends on:** LB-032
- **Acceptance criteria:**
  - disallowed file types blocked
  - suspicious files quarantined or rejected

### LB-086 Add API rate limits for sensitive endpoints
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-015
- **Acceptance criteria:**
  - login-adjacent and upload initiation endpoints rate limited

### LB-087 Add service health and readiness endpoints
- **Priority:** P0
- **Owner:** backend
- **Depends on:** LB-001
- **Acceptance criteria:**
  - API health endpoint exists
  - worker heartbeat visible

### LB-088 Add integration test coverage for critical flows
- **Priority:** P0
- **Owner:** QA + engineering
- **Depends on:** LB-020 through LB-080
- **Acceptance criteria:**
  - create workspace
  - upload file
  - confirm mapping
  - validate
  - reconcile
  - resolve issue
  - close period
  - export pack

### LB-089 Add sample fixture library from real sanitized customer files
- **Priority:** P0
- **Owner:** founder + backend
- **Depends on:** LB-037
- **Acceptance criteria:**
  - at least 5 realistic sample source files
  - fixture coverage across happy path and failure path

### LB-090 Add pilot readiness checklist
- **Priority:** P0
- **Owner:** founder + QA
- **Depends on:** most P0 items
- **Acceptance criteria:**
  - list of launch blockers maintained
  - known gaps documented
  - support response process defined

### LB-091 Security review of tenant isolation and privileged actions
- **Priority:** P0
- **Owner:** backend + founder
- **Depends on:** LB-015, LB-078
- **Acceptance criteria:**
  - cross-tenant access tests pass
  - support access audit path tested
  - approval bypass attempts blocked

### LB-092 Performance review on import and reconciliation paths
- **Priority:** P1
- **Owner:** backend
- **Depends on:** LB-050, LB-058
- **Acceptance criteria:**
  - realistic batch volume benchmark run
  - no obvious N+1 or timeout path on pilot data size

## 6. Critical Path

The critical path for MVP readiness is:

LB-001 → LB-006 → LB-007 → LB-011 → LB-013 → LB-014 → LB-022 → LB-031 → LB-032 → LB-033 → LB-037 → LB-038 → LB-042 → LB-046 → LB-049 → LB-050 → LB-053 → LB-054 → LB-057 → LB-058 → LB-063 → LB-064 → LB-066 → LB-067 → LB-071 → LB-072 → LB-073 → LB-074 → LB-077 → LB-079 → LB-088

## 7. Definition of Done

A backlog item is done only when:
- code is merged
- tests are added or updated
- audit behavior is covered if relevant
- role/permission behavior is covered if relevant
- happy path is demoable in staging
- failure state is visible and understandable

## 8. Founder Notes

Do not let the build drift into:
- direct POS integrations before import workflows are stable
- AI-first complexity before deterministic mapping is solid
- analytics polish before the pipeline works
- custom rule builders before internal rule packs are proven

The core product win is still the same:
**clean messy files, surface what is wrong, help the team close the month without chaos.**