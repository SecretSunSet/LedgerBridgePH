# LedgerBridge PH — MVP Screen Flow

## Purpose
This document translates the business plan and functional requirements into a practical MVP screen flow for the first launch. The MVP stays focused on one beachhead: Philippine F&B businesses with 2–20 outlets that already use a POS, spreadsheets, and delivery app exports.

## Product goal
Help operators and finance teams move from messy branch/channel sales files to clean, reconcilable, accountant-ready output without forcing a POS replacement.

## Core workflow
1. Create business
2. Add branches and channels
3. Upload source files
4. Map fields
5. Normalize records
6. Validate data
7. Reconcile totals
8. Resolve exceptions
9. Close reporting period
10. Export outputs

---

## Screen map

### 1. Landing / Sign-in
**Goal:** Get the user into the product with minimal friction.

**Primary actions**
- Sign in
- Request demo
- Start workspace setup

**Key UI blocks**
- Value proposition
- Secure sign-in form
- “What you can upload” examples

**MVP notes**
- Email/password is enough for v1
- SSO can wait

---

### 2. Workspace Setup
**Goal:** Create the business container.

**Primary actions**
- Enter business name
- Enter tax profile basics
- Set default reporting cadence
- Invite first teammate

**Fields**
- Business name
- Trade name
- Tax ID / TIN
- Registered address
- Reporting month start
- Time zone

**System behavior**
- Creates the `Business` record
- Creates default admin user
- Sends optional teammate invite

---

### 3. Branches & Channels Setup
**Goal:** Define where sales come from.

**Primary actions**
- Add branch/outlet
- Add sales channel
- Assign source types

**Branch fields**
- Branch name
- Branch code
- Region/city
- Active status

**Channel examples**
- Walk-in
- Dine-in
- GrabFood
- Foodpanda
- Website
- Marketplace

**System behavior**
- Creates `Branch` and `Channel` records
- Enables source tagging during uploads

---

### 4. Import Dashboard
**Goal:** Give users one place to upload or manage source files.

**Primary actions**
- Upload CSV/XLSX file
- Pick reporting period
- Tag file to branch, channel, and source type
- Reuse a saved template

**Key UI blocks**
- Upload panel
- Batch history
- Import status cards
- “Needs mapping” queue

**Supported source types in MVP**
- POS export
- Delivery app export
- Spreadsheet sales summary
- Accounting handoff file

---

### 5. File Review & Mapping
**Goal:** Convert raw file columns into the LedgerBridge canonical schema.

**Primary actions**
- Review sample rows
- Accept or edit proposed mappings
- Confirm date/amount parsing
- Save mapping template

**AI role**
- Suggest likely mappings
- Detect probable file type
- Flag ambiguous fields

**Non-AI guardrails**
- Deterministic rules run first
- User approval required
- High-risk fields stay manual when confidence is low

**Canonical fields (examples)**
- `transaction_date`
- `invoice_number`
- `branch_code`
- `channel`
- `gross_sales`
- `discount_amount`
- `net_sales`
- `vat_amount`
- `status`
- `void_flag`
- `refund_flag`

---

### 6. Import Results / Validation Screen
**Goal:** Show what passed, what failed, and what needs attention.

**Primary actions**
- Review row counts
- Open validation issues
- Download rejected rows
- Re-upload corrected file

**Validation examples**
- Missing invoice numbers
- Duplicate invoice numbers
- Invalid dates
- Non-numeric amounts
- Missing branch assignments
- Status values not recognized
- Broken sequences

**Key outputs**
- Clean rows
- Warning rows
- Blocking-error rows

---

### 7. Reconciliation Workspace
**Goal:** Compare source totals and find mismatches.

**Primary actions**
- Choose reconciliation run
- Compare branch/channel totals
- Drill into mismatches
- Approve acceptable variances

**Comparison layers**
- POS vs branch summary
- POS vs delivery app export
- Branch totals vs head office consolidation
- Invoice totals vs accounting handoff

**Key UI blocks**
- Variance summary cards
- Branch/channel matrix
- Trend by reporting period
- “Top issues” list

---

### 8. Exception Queue
**Goal:** Make problem resolution the main working surface.

**Primary actions**
- Filter by severity, branch, channel, period, issue type
- Edit allowed fields
- Merge duplicates
- Add notes
- Mark exception as resolved, approved, or ignored
- Assign issue to teammate

**Exception statuses**
- Open
- In review
- Resolved
- Approved exception
- Ignored with note

**Design principle**
This is the operational heart of the product. Users should spend more time here than in dashboards.

---

### 9. Period Close Screen
**Goal:** Lock a reporting period once the issue threshold is acceptable.

**Primary actions**
- Review summary
- View unresolved blockers
- Approve close
- Reopen if authorized

**Close conditions**
- Required uploads complete
- No blocking errors
- Variance within approved threshold
- Reviewer role present

**System behavior**
- Locks records
- Writes audit trail entry
- Generates export-ready snapshot

---

### 10. Exports & Reports
**Goal:** Produce useful outputs for finance, management, and compliance prep.

**Primary actions**
- Export clean transaction data
- Export reconciliation summary
- Export variance report
- Export exception log
- Export accountant handoff pack

**MVP outputs**
- CSV/XLSX transaction export
- PDF summary pack
- Audit log export

---

### 11. Audit Trail
**Goal:** Provide trust and traceability.

**Primary actions**
- Search activity
- View who changed what
- Filter by period, user, branch, record type

**Events captured**
- File upload
- Mapping edit
- Record edit
- Exception resolution
- Period close/reopen
- Export generation

---

### 12. Settings
**Goal:** Manage reusable system configuration.

**Primary actions**
- Manage users and roles
- Manage branches and channels
- Manage mapping templates
- Manage thresholds and rules

---

## Primary user journeys

### Journey A: First-time onboarding
1. Sign in
2. Create workspace
3. Add branches and channels
4. Upload first POS file
5. Map fields
6. Save template
7. Review validation results
8. Run first reconciliation

### Journey B: Monthly operations
1. Open reporting period
2. Upload new files
3. Auto-apply saved templates
4. Review validation issues
5. Resolve exceptions
6. Approve period close
7. Export accountant pack

### Journey C: Manager oversight
1. Open dashboard
2. Review unresolved exceptions
3. Check variance by branch
4. Approve or reject close request
5. Download monthly summary

---

## Role-based access for MVP

### Owner / Admin
- Full access
- Can manage workspace, users, rules, and period close

### Finance / Bookkeeper
- Upload files
- Map fields
- Resolve exceptions
- Generate exports
- Cannot change workspace ownership

### Reviewer / Accountant
- Review exceptions
- Comment
- Approve close
- Download exports

---

## Key MVP components behind the screens
- Authentication
- Business setup service
- Branch/channel registry
- Import pipeline
- Mapping engine
- AI suggestion service
- Normalization service
- Validation engine
- Reconciliation engine
- Exception workflow
- Audit logging
- Export service

---

## Guardrails for v1
- No full POS replacement
- No chatbot-first workflow
- No fully autonomous compliance decisions
- No real-time integrations required at launch
- No multi-industry customization beyond rule packs and templates

---

## Recommended release sequence

### Phase 1 — Must-have MVP
- Workspace setup
- Branch/channel setup
- CSV/XLSX uploads
- Mapping with AI suggestions
- Validation engine
- Reconciliation basics
- Exception queue
- Exports
- Audit trail

### Phase 2 — Fast follow
- Saved import fingerprints
- More file templates
- Bulk exception actions
- Better reviewer workflow
- Email notifications

### Phase 3 — Expansion
- Direct POS connectors
- Marketplace connectors
- Accountant portal
- Retail and e-commerce rule packs

---

## North-star product promise
**Upload your branch sales files and delivery reports, and LedgerBridge will show you what is wrong before your accountant does.**
