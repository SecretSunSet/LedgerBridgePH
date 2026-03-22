|     |
|-----|

LedgerBridge PH  
Functional Requirements Document

MVP scope, workflows, modules, data model, and guardrails

| **Prepared for** | Ejay                           |
|------------------|--------------------------------|
| **Project**      | Working title: LedgerBridge PH |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Document intent</strong></p>
<p>This document packages the business and product decisions discussed
so far into a working plan that can be used for execution, partner
conversations, and early customer validation. It is written as a
practical operating document, not a pitch-deck substitute.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

<img src="media/image1.png" style="width:6.45in;height:1.97083in" />

Prepared on 22 March 2026. Assumptions and source references appear in
the appendix.

1\. Document purpose

This document translates the product direction discussed so far into a
functional specification for design, engineering, onboarding, and pilot
execution. It is written for a small product team building an MVP, not
for a large procurement-driven software program.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Product mission</strong></p>
<p>Help SMB operators and finance teams turn messy sales and invoice
data into a clean, explainable, reconcilable record before period
close.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

2\. Product summary

LedgerBridge PH is a web-based reconciliation and readiness platform for
Philippine SMBs. It ingests sales-related data from spreadsheets and
system exports, maps the data into a common model, validates fields and
sequences, reconciles totals across branches and channels, routes issues
into an exception workspace, and generates audit-ready export packs.

Design principles

> **•** One core workflow across industries; different rule packs and
> templates per vertical.
>
> **•** AI is assistive, never the final authority on
> compliance-sensitive records.
>
> **•** The app should reduce manual cleanup, not create new operational
> work.
>
> **•** Every material change must be traceable through logs, notes, and
> approval states.
>
> **•** File-first beats integration-first for MVP speed and customer
> learning.

3\. Scope

| **In MVP**                                | **Not in MVP**                                       |
|-------------------------------------------|------------------------------------------------------|
| Business, branch, channel, and user setup | Full POS replacement                                 |
| CSV and Excel imports                     | Live POS integrations on day one                     |
| Saved mapping templates                   | Marketplace-native integrations on day one           |
| Validation and reconciliation engine      | Accounting ledger or journal engine                  |
| Exception queue and approvals             | Mobile-first field app                               |
| Reports, exports, and audit trail         | Invoice issuance engine / BIR accreditation workflow |

4\. Primary users and roles

| **Role**                  | **Main goals**                                               | **Typical permissions**                               |
|---------------------------|--------------------------------------------------------------|-------------------------------------------------------|
| Owner / admin             | See readiness status, approve period close, monitor branches | Full access, billing, exports, approvals              |
| Finance manager           | Investigate mismatches, assign tasks, approve exceptions     | All operational modules except billing                |
| Bookkeeper / accountant   | Review records, resolve issues, export clean files           | Imports, mapping review, exception handling, exports  |
| Ops manager / branch lead | Validate branch-specific issues                              | Limited view into branch data and assigned exceptions |
| Viewer                    | Read dashboards and reports                                  | Read-only                                             |

5\. Core entities

| **Entity**         | **Purpose**                                  | **Key fields**                                                 |
|--------------------|----------------------------------------------|----------------------------------------------------------------|
| Business           | Top-level tenant                             | name, tax_id, address, classification, timezone                |
| Branch             | Physical outlet or reporting unit            | business_id, code, name, address, status                       |
| Channel            | Sales channel within a business              | branch_id, type, name, external_ref                            |
| Data source        | Origin of incoming data                      | source_type, template_id, vendor_name                          |
| Import batch       | One upload or ingestion event                | uploaded_by, filename, period, status                          |
| Raw row            | Preserved source row                         | batch_id, row_number, raw_payload                              |
| Transaction        | Canonical normalized record                  | date, invoice_number, gross, net, vat, status, branch, channel |
| Exception          | A flagged issue requiring review or decision | type, severity, state, assigned_to, rationale                  |
| Reconciliation run | One validation / match execution             | scope, parameters, summary_counts                              |
| Reporting period   | Time window being closed                     | period_start, period_end, close_state, approved_by             |
| Audit log          | Immutable history                            | actor, action, timestamp, target_type, target_id               |

6\. End-to-end workflow

<img src="media/image1.png" style="width:6.45in;height:1.97083in" />

Core user journey for the MVP.

Workflow steps

**1. Create business** User sets up the company, branches, channels,
roles, and default reporting settings.

**2. Upload source files** User uploads CSV or Excel exports and tags
them to a period, branch, channel, or source type.

**3. Map fields** System proposes field mappings through deterministic
rules first and AI suggestions second. User confirms the mapping.

**4. Normalize records** App converts raw rows into a canonical schema
while preserving the original source rows.

**5. Validate data** System runs required-field checks, duplicate
detection, date and amount parsing, sequence checks, and rule-pack
validations.

**6. Reconcile totals** System compares totals across files, channels,
branches, and summary layers to find mismatches and missing records.

**7. Work exceptions** Users review flagged issues, edit fields where
permitted, upload replacements, add notes, approve exceptions, or ignore
with reason.

**8. Close period** Authorized users approve a reporting period once the
exception threshold is acceptable.

**9. Export outputs** User downloads reports, audit logs, exception
summaries, and accountant-ready data packs.

7\. Module requirements

7.1 Business and organization setup

> **•** The system shall allow creation of a business workspace with
> legal name, tax identifier, address, timezone, and reporting
> preferences.
>
> **•** The system shall allow creation and activation/deactivation of
> multiple branches per business.
>
> **•** The system shall allow creation of channels such as dine-in,
> delivery platform, e-commerce marketplace, or walk-in.
>
> **•** The system shall allow role-based user invitations with owner,
> finance manager, accountant, operator, and viewer roles.
>
> **•** The system shall preserve audit entries for all changes to setup
> records.

7.2 Import management

> **•** The system shall accept CSV and XLSX uploads in MVP.
>
> **•** The user shall be able to tag an upload with branch, channel,
> source type, and target reporting period.
>
> **•** The system shall create an import batch record for every upload
> and preserve the original file metadata.
>
> **•** The system shall show import status values such as uploaded,
> mapped, normalized, failed, validated, reconciled, and archived.
>
> **•** The system shall allow re-upload of a corrected file while
> preserving the older batch history.

7.3 Mapping engine

> **•** The system shall support a canonical field library including
> invoice_number, transaction_date, branch_code, channel, gross_amount,
> net_amount, discount_amount, vat_amount, payment_method, status,
> void_flag, refund_flag, customer_name, and tin when relevant.
>
> **•** The system shall support reusable mapping templates per source
> type and customer.
>
> **•** The system shall allow a user to review source columns, sample
> values, and proposed target fields before confirmation.
>
> **•** The system shall not finalize any uncertain field mapping
> without user confirmation.
>
> **•** The system shall allow users to save confirmed mappings as
> reusable templates.

7.4 Normalization

> **•** The system shall transform mapped rows into the canonical
> transaction model.
>
> **•** The system shall preserve row-level linkage from canonical
> records back to the original import batch and source row number.
>
> **•** The system shall standardize date, amount, and status formats
> where possible.
>
> **•** The system shall log normalization failures and expose them as
> actionable errors.

7.5 Validation engine

> **•** The system shall run general validations: required fields,
> duplicate rows, duplicate invoice numbers, non-parseable dates,
> invalid numeric values, missing branch assignment, and negative totals
> where not allowed.
>
> **•** The system shall run sequence validations on invoice numbering
> where a sequence rule is configured.
>
> **•** The system shall support rule packs by vertical and source type.
>
> **•** The system shall classify findings by severity: blocking,
> warning, informational.
>
> **•** The system shall produce machine-readable validation results and
> a human-readable issue summary.

7.6 Reconciliation engine

> **•** The system shall compare totals across configured sources,
> branches, channels, and reporting layers.
>
> **•** The system shall support rule patterns such as POS total vs
> branch summary, delivery app sales vs recorded delivery channel total,
> summary sheet vs consolidated monthly total, and invoice total vs
> accounting handoff total.
>
> **•** The system shall create reconciliation result records showing
> matched, mismatched, missing, and unexplained values.
>
> **•** The system shall support tolerance settings where an
> organization allows minor rounding differences.

7.7 Exception workspace

> **•** The system shall show exceptions in a queue with filters for
> severity, state, branch, period, source, and assignee.
>
> **•** Each exception shall display the issue type, affected records,
> detection source, suggested next action, and change history.
>
> **•** Users with permission shall be able to edit fields, merge
> duplicates, mark as valid exception, assign ownership, add notes, or
> resolve.
>
> **•** Ignored exceptions shall require a reason.
>
> **•** Resolved exceptions shall show who resolved them and when.

7.8 Period close and approvals

> **•** The system shall allow reporting periods such as daily close,
> weekly close, and monthly close.
>
> **•** Only authorized roles shall be able to mark a period as ready
> for approval or closed.
>
> **•** Closing a period shall lock the period from casual edits while
> still preserving controlled override options for admins.
>
> **•** Any post-close changes shall create explicit audit records and
> optionally reopen the period status.

7.9 Reports and exports

> **•** The system shall generate at least four exportable outputs in
> MVP: exception log, reconciliation summary, normalized transaction
> export, and audit trail report.
>
> **•** Exports shall be available in CSV and one readable office format
> for summaries.
>
> **•** The system shall provide a dashboard view with counts of open
> exceptions, branch-level health, import status, and recent close
> readiness.

8\. AI-assisted mapping specification

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>AI rule</strong></p>
<p>AI proposes; rules verify; user approves; templates
remember.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

8.1 Intended use

> **•** Interpret ambiguous column names and sample values.
>
> **•** Suggest likely mappings for unseen file formats.
>
> **•** Infer probable date or amount columns.
>
> **•** Identify likely file type, such as POS export, payout report,
> branch summary, or marketplace report.
>
> **•** Explain mapping uncertainty and validation errors in plain
> language.

8.2 Guardrails

> **•** AI suggestions shall always include a confidence score or
> confidence band.
>
> **•** AI shall not silently rewrite mapped target fields after user
> approval.
>
> **•** AI shall not make final compliance decisions or override
> deterministic validation failures.
>
> **•** AI-generated suggestions shall be logged for transparency and
> debugging.
>
> **•** The product shall fall back to manual mapping if AI confidence
> is low or unavailable.

8.3 Post-mapping verification

> **•** After mapping, the system shall run sanity checks such as
> parseability, value distribution, uniqueness, and relationship checks
> (for example gross \>= net where applicable).
>
> **•** The system shall surface suspicious mappings before
> normalization is finalized.
>
> **•** Confirmed mappings shall become reusable templates; AI should be
> needed less over time for the same customer.

9\. System architecture and data flow

<img src="media/image2.png" style="width:6.45in;height:2.42823in" />

Illustrative MVP architecture. Actual service boundaries can stay simple
until scale requires separation.

> **•** Web application layer for business setup, imports, exception
> handling, and reports.
>
> **•** Application API responsible for tenant isolation, permissions,
> orchestration, and audit logging.
>
> **•** Import pipeline for parsing files and creating raw row records.
>
> **•** Mapping and normalization service using rule libraries and
> optional AI assistance.
>
> **•** Validation and reconciliation engine with pluggable rule packs.
>
> **•** Relational storage for tenant, transaction, exception, and audit
> entities; object storage for uploaded files.

10\. Permissions matrix

| **Capability**           | **Owner** | **Finance manager** | **Accountant** | **Ops manager** | **Viewer** |
|--------------------------|-----------|---------------------|----------------|-----------------|------------|
| Manage business settings | Yes       | Limited             | No             | No              | No         |
| Upload source files      | Yes       | Yes                 | Yes            | Limited         | No         |
| Confirm mappings         | Yes       | Yes                 | Yes            | No              | No         |
| Resolve exceptions       | Yes       | Yes                 | Yes            | Limited         | No         |
| Approve period close     | Yes       | Yes                 | No             | No              | No         |
| Export all reports       | Yes       | Yes                 | Yes            | Limited         | View only  |
| View dashboards          | Yes       | Yes                 | Yes            | Yes             | Yes        |

11\. Non-functional requirements

| **Area**       | **Requirement**                                                                                                                                 |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Security       | Tenant data isolation, authenticated access, role-based authorization, encrypted transport, and basic secret management are mandatory.          |
| Auditability   | All imports, mapping confirmations, material record edits, exception state changes, approvals, and exports must be logged.                      |
| Performance    | Typical file upload and first-pass parsing for SMB-sized CSV/XLSX batches should complete fast enough to support an interactive setup workflow. |
| Reliability    | Batch jobs must be resumable or rerunnable without corrupting source data or losing historical traces.                                          |
| Data retention | Uploaded source files and normalized outputs must follow configurable retention and archival rules.                                             |
| Explainability | Users must be able to understand why an exception or reconciliation mismatch was created.                                                       |
| Usability      | The app must be operable by non-technical finance users without developer involvement after onboarding.                                         |

12\. MVP acceptance criteria

| **Area**       | **Release-ready condition**                                                                                                  |
|----------------|------------------------------------------------------------------------------------------------------------------------------|
| Account setup  | A new business can be created with at least three branches, multiple channels, and role-based users.                         |
| Imports        | User can upload CSV/XLSX files and successfully map at least two distinct source formats.                                    |
| Mapping        | AI-assisted suggestions work for unseen files, but user review is required before confirmation.                              |
| Validation     | The system reliably flags missing fields, duplicate invoice numbers, duplicate rows, invalid dates, and missing branch tags. |
| Reconciliation | The system can reconcile at least three core F&B scenarios across branch and channel totals.                                 |
| Exceptions     | Users can filter, assign, comment on, resolve, or ignore exceptions with reasons.                                            |
| Close workflow | An authorized user can close a monthly period and generate export outputs after review.                                      |
| Exports        | The system produces a normalized transaction export, reconciliation summary, exception log, and audit report.                |

13\. Analytics and product instrumentation

> **•** Track time from upload to mapped state.
>
> **•** Track percentage of columns auto-mapped vs manually mapped.
>
> **•** Track number of open exceptions per batch, branch, and period.
>
> **•** Track mean time to resolve exceptions.
>
> **•** Track export usage by report type.
>
> **•** Track onboarding time per account and template reuse rate.
>
> **•** Track how often AI suggestions are accepted, edited, or
> rejected.

14\. Implementation phases

| **Phase** | **Focus**              | **Deliverables**                                                                                |
|-----------|------------------------|-------------------------------------------------------------------------------------------------|
| Phase 1   | Core MVP               | Setup, uploads, mapping, normalization, validation, reconciliation, exception queue, exports    |
| Phase 2   | Vertical hardening     | F&B-specific rule packs, better dashboards, template libraries, accountant handoff improvements |
| Phase 3   | Selective integrations | POS import adapters, marketplace/payout connectors, richer close workflows                      |
| Phase 4   | Expansion options      | Retail and e-commerce presets, partner APIs, optional readiness/compliance modules              |

15\. Open questions and assumptions

> **•** Exact canonical field list will expand after reviewing real
> pilot customer files.
>
> **•** Some industry-specific validations may require domain review by
> a finance or tax adviser.
>
> **•** The MVP assumes that CSV/XLSX imports are enough to win early
> pilots.
>
> **•** Billing, subscription management, and customer support tooling
> can be lightweight at launch.
>
> **•** This specification intentionally avoids designing the product as
> an official BIR-accredited invoice issuing system in phase one.

Appendix A. Regulatory context references

> \[1\] Bureau of Internal Revenue, Revenue Regulations No. 11-2025.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2025.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2025.pdf)
>
> \[2\] Bureau of Internal Revenue, Revenue Regulations No. 26-2025.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf)
>
> \[3\] Bureau of Internal Revenue, RR 11-2025 Digest.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2025%20Digest.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2025%20Digest.pdf)
>
> \[4\] Bureau of Internal Revenue, Revenue Memorandum Order No. 24-2023
> Digest.
> [<u>https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf</u>](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf)
