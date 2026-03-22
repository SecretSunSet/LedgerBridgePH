
# LedgerBridge PH  
## MVP v1 Build Roadmap  
**Version:** 1.0  
**Date:** 22 March 2026  
**Prepared for:** Ejay  

> **Document purpose**  
> This roadmap turns the product and architecture into an execution plan. It assumes a lean MVP with a strong bias toward shipping, pilot learning, and fast iteration rather than overbuilding.

## 1. Roadmap Goal

Ship an MVP that allows a pilot F&B customer to:

1. set up a business
2. define branches and channels
3. upload source files
4. confirm mappings
5. run validation and reconciliation
6. resolve exceptions
7. close a reporting period
8. export clean outputs

## 2. Operating Assumptions

### 2.1 Recommended lean team

| Role | Allocation | Notes |
|---|---:|---|
| Founder / product lead | full-time | scope, product decisions, customer feedback |
| Full-stack engineer | full-time | frontend + backend |
| Backend / data engineer | full-time | imports, jobs, database, rules engine |
| Product designer | part-time | workflow clarity and dev handoff |
| QA support | part-time | critical-path testing before pilot |

### 2.2 Solo-founder fallback

If this is built mostly solo, the sequence stays the same but the scope must be tighter:

- one source type at a time
- fewer validation rules
- one approval path only
- fewer dashboards
- exports over integrations

### 2.3 Planning horizon

This roadmap assumes a **16-week MVP plan** split into:

- 2 weeks discovery and technical setup
- 10 weeks core product build
- 2 weeks hardening and pilot readiness
- 2 weeks live pilot support and fixes

## 3. Delivery Principles

1. **Build the pipeline before polishing analytics**
2. **Do not build direct integrations before file-upload workflows work**
3. **Do not overdesign approvals**
4. **Use real sample files by Week 2**
5. **Freeze MVP scope by Week 4**
6. **Prioritize data lineage and auditability over visual extras**

## 4. MVP Scope Lock

### 4.1 Must-have scope

- business setup
- branches and channels
- CSV/XLSX imports
- saved mapping templates
- AI-assisted mapping suggestions
- normalization
- core validation rules
- reconciliation summary
- exception queue
- period close readiness and finalization
- export packs
- audit/activity trail

### 4.2 Can-wait scope

- direct POS integrations
- marketplace API pulls
- advanced dashboards
- deep support console
- complex workflow automation
- custom customer-authored rules
- native mobile app

## 5. Phase Plan

## Phase 0 — Week 1 to 2  
### Discovery, sample data, and architecture lock

**Objectives**

- confirm MVP cut line
- lock core flows and state machines
- collect realistic sample datasets
- finalize stack and repo structure

**Workstreams**

**Product**

- define pilot persona and workflow priorities
- finalize module list
- finalize state machine decisions
- create acceptance criteria for first 3 screens

**Design**

- lock structure for setup, imports, exceptions, reconciliation, period close
- stop broad visual exploration
- shift to component/state specifications

**Engineering**

- create monorepo or repo structure
- set up environments
- initialize frontend, backend, database, worker
- define migration strategy
- define coding standards and CI basics

**Deliverables**

- technical architecture doc
- system design / engineering spec
- roadmap
- sample data fixture set
- initial schema draft

**Exit criteria**

- no unresolved architecture decision blocking Week 3 build
- realistic sample files are in hand
- database migration flow is working

---

## Phase 1 — Week 3 to 4  
### Foundation and tenancy

**Objectives**

- make the app bootable end to end
- establish identity, tenancy, and configuration backbone

**Build items**

- authentication
- business creation
- membership model
- roles and permissions scaffold
- branch and channel CRUD
- reporting period entity
- audit event framework
- base app shell and navigation

**Technical tasks**

- tenant-aware query helpers
- common API error model
- request IDs and structured logs
- staging environment deployment

**Deliverables**

- sign in
- create business
- add branches/channels
- see workspace shell
- audit events on config changes

**Exit criteria**

- new tenant can be created without manual DB edits
- permissions behave correctly in basic flows

---

## Phase 2 — Week 5 to 6  
### Imports and file pipeline

**Objectives**

- accept real source files and track them cleanly

**Build items**

- file upload flow
- object storage integration
- source file metadata
- import batch lifecycle
- parse CSV/XLSX
- batch history view
- retry/reprocess basics

**Technical tasks**

- checksum handling
- parser abstraction
- safe upload validation
- job queue wiring
- progress status updates

**Deliverables**

- user uploads file
- batch enters processing
- parsed output available
- failed parse surfaces error

**Exit criteria**

- at least 3 realistic sample files parse successfully
- bad files fail safely with visible reasons

---

## Phase 3 — Week 7 to 8  
### Mapping, normalization, and templates

**Objectives**

- transform messy headers into stable canonical records

**Build items**

- mapping review screen
- deterministic header alias rules
- AI-assisted mapping suggestion
- mapping confidence output
- template save and reuse
- normalization pipeline
- canonical transaction persistence

**Technical tasks**

- LLM provider wrapper
- prompt minimization for privacy
- parser hints for dates/numbers/booleans
- normalized record lineage
- row-level failure capture

**Deliverables**

- mapping suggestion works
- user confirms mapping
- template reuse works on next upload
- normalized records appear in DB

**Exit criteria**

- same file format can be re-imported with near-zero mapping friction
- normalization is deterministic and testable

---

## Phase 4 — Week 9 to 10  
### Validation and exceptions

**Objectives**

- make the product actually useful

**Build items**

- validation rule framework
- first rule packs
- batch validation results
- exception issue creation
- exception list screen
- notes, assignment, ignore-with-reason
- issue resolution and reopen actions

**Initial rules**

- duplicate invoice
- invalid TIN
- missing required fields
- invalid amounts
- broken sequence
- tax mismatch
- branch mismatch

**Technical tasks**

- rule versioning
- issue deduplication logic
- audit entries for issue actions
- filters and search for issues

**Deliverables**

- validation runs after normalization
- exception queue shows actionable issues
- users can work issue lifecycle

**Exit criteria**

- sample bad data generates believable and usable issues
- issue state history is preserved

---

## Phase 5 — Week 11 to 12  
### Reconciliation, period close, and exports

**Objectives**

- complete the operational loop

**Build items**

- reconciliation run creation
- branch/channel variance summaries
- reconciliation dashboard
- close readiness checks
- approval state strip
- finalization flow
- export request and generation
- export download screen

**Technical tasks**

- aggregate queries
- threshold logic
- lock behavior
- export versioning
- signed download URLs

**Deliverables**

- reconciliation summary by period
- blocked vs ready close behavior
- period finalization creates export packs

**Exit criteria**

- a sample month can be taken from upload through close
- locked period behavior is enforced

---

## Phase 6 — Week 13 to 14  
### Hardening, QA, and pilot readiness

**Objectives**

- reduce demo fragility and pilot risk

**Work items**

- permission testing
- tenant isolation testing
- import edge-case fixes
- queue retry improvements
- observability dashboards
- backup verification
- copy and state cleanup
- support runbook draft

**Product tasks**

- confirm pilot onboarding script
- define support SLAs
- define “known limitations” list for pilot

**Deliverables**

- staging demo environment
- launch checklist
- pilot training materials
- data import playbook

**Exit criteria**

- no unresolved severity-1 blockers
- pilot customer can be onboarded with documented steps

---

## Phase 7 — Week 15 to 16  
### Pilot onboarding and launch learning

**Objectives**

- use the product with one or more real pilot customers
- collect operational truth

**Work items**

- onboard first pilot tenant
- import real branch files
- observe mapping friction
- observe rule noise
- tune exception severities
- fix highest-friction issues fast
- log post-MVP backlog

**Deliverables**

- 1–3 pilot tenants onboarded
- first live month-end / period-close rehearsal
- validated list of v1.1 priorities

**Exit criteria**

- customer can operate core loop with acceptable support help
- founder has enough signal to sell next accounts

## 6. Sprint-Level View

| Sprint | Theme | Main output |
|---|---|---|
| Sprint 1 | Setup + architecture | stack, repos, schema draft, app shell |
| Sprint 2 | Tenancy + config | auth, business, branches, channels |
| Sprint 3 | Imports | file intake, batch history, parsing |
| Sprint 4 | Mapping | mapping review, template reuse, normalization |
| Sprint 5 | Validation | rule engine, issue creation, exceptions screen |
| Sprint 6 | Reconciliation | variance engine, reconciliation workspace |
| Sprint 7 | Period close + exports | readiness checks, finalization, export packs |
| Sprint 8 | Hardening + pilot | QA, monitoring, pilot onboarding |

## 7. Work Breakdown by Track

### 7.1 Product / design track

- final page-state inventory
- workflow copy
- component specs for core modules
- acceptance criteria
- pilot onboarding checklist

### 7.2 Frontend track

- auth and navigation shell
- setup flows
- upload and mapping UI
- exception queue
- reconciliation screens
- close and export screens

### 7.3 Backend / data track

- schema and migrations
- tenant enforcement
- file pipeline
- mapping engine
- validation rules
- reconciliation jobs
- export generation
- audit trail

### 7.4 Ops / QA track

- CI/CD
- env config
- backups
- staging
- smoke tests
- support runbooks

## 8. Critical Path

The true critical path is:

1. tenancy and roles
2. file upload and parsing
3. mapping and normalization
4. validation and exceptions
5. reconciliation
6. period close
7. exports

If any of those slip, the MVP is not truly usable.

## 9. Technical Milestones

| Milestone | Date target | Success condition |
|---|---|---|
| M1 Architecture locked | end of Week 2 | no major unresolved design blockers |
| M2 Tenant setup live | end of Week 4 | first workspace created end to end |
| M3 Imports live | end of Week 6 | real files upload and parse |
| M4 Exceptions live | end of Week 10 | meaningful issue list from validation |
| M5 Full month-end loop | end of Week 12 | upload → reconcile → close → export works |
| M6 Pilot ready | end of Week 14 | hardened staging/prod and runbooks ready |
| M7 Pilot signal | end of Week 16 | real user feedback and backlog confidence |

## 10. Definition of Done by Phase

A phase is done only if:

- code is merged
- migrations are applied
- happy path works in staging
- key failure path is tested
- audit trail exists where needed
- basic observability exists
- acceptance criteria are checked

## 11. Quality Gates

### Gate A — after Phase 2

- file uploads succeed
- parser handles key sample files
- no tenant leakage in file metadata

### Gate B — after Phase 4

- rules generate useful issues
- issue states behave correctly
- noisy rules removed or downgraded

### Gate C — after Phase 5

- reconciliation results are stable
- close state logic is understandable
- exports match visible summaries

### Gate D — before pilot

- monitoring exists
- backup and restore path confirmed
- known limitations documented
- support process defined

## 12. Metrics to Track During Build

### Product metrics

- time to first successful import
- mapping confirmation time
- validation issue volume per file
- average time to resolve issue
- time from first upload to close-ready state

### Engineering metrics

- deployment frequency
- test pass rate
- failed job rate
- queue backlog depth
- bug count by severity
- production error rate

## 13. Pilot Readiness Checklist

Before onboarding the first live tenant, confirm:

- production environment stable
- backups enabled
- admin support access controlled
- sample data removed from prod
- TOS/privacy placeholders prepared
- customer onboarding doc ready
- issue triage workflow ready
- SLA expectations documented
- export output reviewed manually

## 14. Recommended Post-MVP v1.1 Backlog

Only after pilot learning:

1. direct POS integrations
2. delivery-platform direct imports
3. richer variance drilldowns
4. exception SLA timers
5. notification center
6. customer-facing health dashboard improvements
7. richer approval policy controls
8. accountant collaboration features
9. billing/admin console
10. API/webhook surface for larger customers

## 15. Founder's Scope Discipline Rules

Do not add these during MVP unless a pilot blocks without them:

- native mobile app
- custom rule builder
- invoice issuance
- marketplace deep integrations
- overly rich dashboards
- highly flexible workflow automation

## 16. Suggested Weekly Founder Cadence

Every week:

- review top 3 workflow blockers
- review one real dataset
- demo current build
- decide what gets cut, not only what gets added
- update risk register
- talk to at least one target customer or operator

## 17. Final Recommendation

Start engineering now, but keep design refinement alive only where it affects:

- workflow clarity
- state clarity
- permissions clarity
- exception handling
- close/approval safety

Everything else can wait until the product is in real use.
