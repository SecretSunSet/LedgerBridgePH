|     |
|-----|

LedgerBridge PH  
Business Plan

A compliance-readiness and sales-data reconciliation SaaS for Philippine
SMBs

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

<img src="media/image1.png" style="width:6.45in;height:3.06375in" />

Prepared on 22 March 2026. Assumptions and source references appear in
the appendix.

1\. Executive summary

LedgerBridge PH is a vertical SaaS product built to help Philippine
small and mid-sized businesses clean, validate, reconcile, and package
sales and invoice data before it reaches the accountant, the owner, or
the Bureau of Internal Revenue (BIR). The product is intentionally
positioned as a readiness and reconciliation layer rather than a full
POS or a replacement invoicing engine.

The initial wedge is multi-branch food and beverage operators with two
to twenty outlets. These businesses already use a POS, spreadsheets,
delivery platforms, and outside accounting support, but still rely on
manual cleanup each month. That combination creates a recurring,
expensive, and very visible operational problem.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Core thesis</strong></p>
<p>Do not compete head-on as another generic POS, invoicing app, or AI
finance chatbot. Win by becoming the layer that turns messy branch and
channel sales data into something clean, explainable, and
exportable.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Year-1 business objective

> **•** Ship an MVP focused on file imports, mapping, validation,
> reconciliation, exception handling, and accountant-ready exports.
>
> **•** Close 10–20 paying customers in the initial niche and reach
> roughly PHP 170,000 in monthly recurring revenue (the planning
> equivalent of a USD 3,000 MRR goal).
>
> **•** Build repeatable onboarding and template reuse so implementation
> time drops with each new customer.

2\. Problem statement

What hurts today

> **•** Sales data is fragmented across POS exports, spreadsheets,
> delivery apps, branch summary files, and accounting handoff sheets.
>
> **•** The same business often records similar numbers in different
> formats, different cutoffs, and different naming conventions.
>
> **•** Finance teams and owners discover issues late: missing invoice
> numbers, broken sequences, duplicate rows, incorrect branch tagging,
> and totals that do not match from one source to another.
>
> **•** Most SMBs do not want another big system migration. They want
> their current tools to stop creating monthly cleanup pain.

Why existing tools underperform

> **•** POS tools focus on transaction capture, not messy cross-source
> reconciliation.
>
> **•** Accounting tools start too far downstream and assume cleaner
> source data than SMBs usually have.
>
> **•** Spreadsheet-heavy teams can eventually reconcile the data, but
> the work is manual, slow, fragile, and dependent on a few people.
>
> **•** Generic AI tools can summarize issues, but they are not trusted
> to be the source of truth for compliance-sensitive sales records.

3\. Why now

Philippine regulatory direction creates urgency. Revenue Regulations No.
11-2025 defines an electronic invoice as a system-generated invoice in
structured invoice data that can be electronically extracted and
transmitted, and it explicitly says a scanned or photographed paper
invoice does not qualify as an electronic invoice. The same regulation
covers taxpayers engaged in e-commerce or internet transactions, large
taxpayers, users of computerized accounting systems and other invoicing
software, and later-on taxpayers using POS systems once the BIR has the
required storage and processing capability. \[1\]

Revenue Regulations No. 26-2025 extended the compliance period for
covered taxpayers until December 31, 2026, while exempting micro
taxpayers from the mandatory electronic invoicing requirement under the
e-commerce category. That extension matters: it gives SMBs more time,
but it does not remove the need to prepare their data and systems. \[2\]

RR No. 11-2025 also provides additional tax deductions for setting up an
electronic sales reporting system: 100% of setup cost for micro and
small taxpayers and 50% for medium and large taxpayers. \[3\]

The signal from government is not theoretical. BIR procurement documents
published in late 2025 and early 2026 show ongoing maintenance and
support activity for the Electronic Invoicing/Receipting and Sales
Reporting System (EIS), which suggests the operating environment is
still actively being built out and maintained. \[4\]

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Timing implication</strong></p>
<p>The market window is preparation, cleanup, and transition support.
Customers need help getting their data house in order before they need
another official invoicing system.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

4\. Target customer and market entry

The app should not launch as a generic product for all SMEs. The first
target must be narrow enough to close quickly and broad enough to
support referrals.

| **Segment**                   | **Why they fit**                                                                                   | **Buyer**                            | **Sales cycle** | **Priority** |
|-------------------------------|----------------------------------------------------------------------------------------------------|--------------------------------------|-----------------|--------------|
| 2–20 outlet F&B groups        | High branch complexity, daily sales closing pain, delivery-app overlap, owner-visible finance mess | Owner / finance manager / bookkeeper | Fastest         | Primary      |
| Omnichannel e-commerce brands | Marketplace exports, payout mismatches, refunds, COD complexity                                    | Founder / finance lead               | Medium          | Secondary    |
| Small retail chains           | Store-level reporting, voids/returns, branch inconsistency                                         | Owner / finance manager              | Medium          | Tertiary     |

Official MSME statistics show the size of the top of funnel:
Accommodation and Food Service Activities accounted for 190,899 MSME
establishments in the 2023 DTI statistics, while Wholesale and Retail
Trade accounted for 604,313 MSME establishments. \[5\] That does not
mean the beachhead is every MSME in those sectors. The initial
serviceable market is the smaller subset with multiple outlets,
recurring sales complexity, and enough operational maturity to pay.

Ideal customer profile (ICP)

> **•** Philippine business with 2–20 outlets or channels.
>
> **•** Already uses a POS plus spreadsheets or delivery/marketplace
> exports.
>
> **•** Has at least one person responsible for finance cleanup each
> month.
>
> **•** Feels reporting pain at period close, branch close, or
> accountant handoff.
>
> **•** Can pay for software if it clearly reduces errors, delays, and
> owner time.

5\. Product and positioning

Positioning statement

LedgerBridge PH keeps the customer's current sales systems in place and
adds a control layer on top. It imports raw sales files, maps them to a
standard schema, validates the records, reconciles totals across
branches and channels, surfaces exceptions, and exports clean outputs
with an audit trail.

What the product is not

> **•** Not a replacement POS.
>
> **•** Not a general ledger or accounting suite.
>
> **•** Not a chatbot-first AI coach.
>
> **•** Not the first version of a BIR-accredited invoice issuing
> system.

Strategic reason for the wedge

BIR RMO No. 24-2023 covers subscription-based software that generates
invoices or receipts, and requires accreditation for those systems.
\[6\] That is a useful long-term path, but a slower and heavier first
move. The near-term wedge is the reconciliation and readiness layer
around the issuing systems rather than the issuing system itself.

Value proposition

> **•** Reduce monthly cleanup time.
>
> **•** Make missing and inconsistent records visible early.
>
> **•** Create a defensible audit trail for data changes and approvals.
>
> **•** Give owners and accountants a cleaner, branch-aware handoff.
>
> **•** Make eventual e-invoicing readiness less painful.

6\. Product scope and MVP

| **Module**           | **MVP scope**                                                          | **Reason it matters**                                           |
|----------------------|------------------------------------------------------------------------|-----------------------------------------------------------------|
| Business setup       | Create business, branches, channels, user roles                        | Creates the operating structure for all downstream checks       |
| Import engine        | CSV and Excel upload with saved templates                              | Fastest way to get real customer data into the product          |
| Mapping              | Rules + AI suggestions + user confirmation                             | Cuts onboarding time without creating silent data errors        |
| Normalization        | Convert raw data into a canonical transaction model                    | Makes later validation and reconciliation consistent            |
| Validation           | Required fields, duplicates, date/amount checks, sequence gaps         | Finds obvious and risky data quality issues                     |
| Reconciliation       | Compare branch/channel/source totals                                   | This is the main economic value of the app                      |
| Exceptions workspace | Review, comment, resolve, approve, ignore with reason                  | Turns issues into an operational workflow                       |
| Exports              | Reconciliation summary, exception log, accountant handoff, audit trail | Delivers immediate business value even before deep integrations |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>MVP rule</strong></p>
<p>Do not start with real-time integrations, mobile apps, or a broad
analytics suite. File-based workflows are enough to validate the pain
and the willingness to pay.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

7\. Business model and pricing

Pricing should be simple enough to explain in one call and strong enough
to avoid attracting the lowest-value micro businesses.

| **Plan**           | **Indicative price**      | **Best fit**                         | **Notes**                                               |
|--------------------|---------------------------|--------------------------------------|---------------------------------------------------------|
| Single outlet      | PHP 3,500 / month         | Simple branch or one-store operation | Entry plan; limited imports and users                   |
| Growth             | PHP 8,500 / month         | 2–5 outlets                          | Core target package                                     |
| Multi-branch       | PHP 15,000 / month        | 6–15 outlets                         | Higher data volume and more users                       |
| Implementation fee | PHP 7,500–25,000 one-time | Any new account needing setup        | Protects onboarding time and supports template creation |

Revenue logic

> **•** The business does not need hundreds of customers to reach the
> first target.
>
> **•** At an average realized ARPA around PHP 8,500 to PHP 9,000,
> roughly 19–20 customers can reach the planning target of about PHP
> 170,000 MRR.
>
> **•** Implementation fees help cash flow before recurring revenue
> compounds.

<img src="media/image1.png" style="width:6.3in;height:2.9925in" />

Illustrative ramp only. This forecast is a planning model, not a
prediction.

8\. Go-to-market plan

Initial motion: founder-led sales

> **•** Sell directly to owners and finance managers in multi-branch
> F&B.
>
> **•** Use warm introductions, local business circles, direct outreach,
> and accountant referrals.
>
> **•** Lead with a painful promise: 'Upload your sales files and we’ll
> show you what is wrong before month-end.'
>
> **•** Offer an implementation-first pilot rather than a long free
> trial.

Acquisition channels

| **Channel**                     | **Why it works**                                     | **Execution notes**                                                  |
|---------------------------------|------------------------------------------------------|----------------------------------------------------------------------|
| Direct outbound                 | Fastest way to test messaging and pricing            | Target branch-heavy F&B brands and owner-led chains                  |
| Accountant/bookkeeper referrals | Trusted introducers who already see the pain         | Offer partner pricing or referral fees later                         |
| Compliance readiness content    | Creates urgency without sounding like fear marketing | Use guides, webinars, and checklists around reconciliation readiness |
| POS / implementation partners   | Useful later once the product is proven              | Do not rely on this on day one                                       |

Sales process

> **•** Discovery call focused on current monthly close pain.
>
> **•** Sample data intake using two to four recent files.
>
> **•** Short diagnostic report showing current issues and likely
> savings.
>
> **•** Paid implementation and setup.
>
> **•** Monthly recurring software relationship after template and
> process go live.

9\. Competitive landscape

The product will sit adjacent to existing POS, accounting, and invoicing
tools rather than replacing all of them. That positioning matters
because the crowded categories already have distribution and feature
depth.

| **Category**                | **What they do well**                                 | **Where LedgerBridge PH wins**                                                         |
|-----------------------------|-------------------------------------------------------|----------------------------------------------------------------------------------------|
| POS vendors                 | Transaction capture, cashier workflows, sales reports | Cross-source cleanup, exception handling, and month-end reconciliation across systems  |
| Accounting tools            | Ledger, bookkeeping, tax workflows                    | Upstream source-data quality and branch/channel reconciliation before accounting entry |
| Invoice / e-invoicing tools | Document generation and compliance workflows          | Messy-data preparation and transition layer without forcing system replacement         |
| Generic BI / spreadsheets   | Flexibility and custom analysis                       | Repeatable validations, audit trail, role-based workflow, and reusable templates       |
| Generic AI tools            | Fast interpretation and summarization                 | Structured operations, controls, and deterministic checks                              |

10\. Operating model

Lean team design for year 1

> **•** Product/engineering founder: product definition, customer
> interviews, roadmap, and technical build leadership.
>
> **•** Implementation/support operator: onboarding, file mapping,
> account setup, and first-line issue triage.
>
> **•** Part-time finance or tax-domain adviser: requirement review,
> export pack logic, terminology, and edge-case validation.
>
> **•** Optional contractor support for UI polish or data import edge
> cases if sales traction appears.

Delivery model

> **•** Implementation should follow a template-driven playbook.
>
> **•** Every new account should result in one or more reusable import
> templates and rule presets.
>
> **•** Support should focus on exceptions, onboarding, and report
> interpretation rather than manual back-office service work.
>
> **•** Do not drift into becoming a pure services agency.

11\. Financial plan

Illustrative year-1 revenue scenario

| **Month** | **Paying customers** | **Avg. realized ARPA** | **End-of-month MRR** |
|-----------|----------------------|------------------------|----------------------|
| Month 1   | 0                    | —                      | —                    |
| Month 2   | 1                    | PHP 3,500              | PHP 3,500            |
| Month 3   | 2                    | PHP 3,500              | PHP 7,000            |
| Month 4   | 3                    | PHP 4,000              | PHP 12,000           |
| Month 5   | 5                    | PHP 5,000              | PHP 25,000           |
| Month 6   | 7                    | PHP 6,000              | PHP 42,000           |
| Month 7   | 9                    | PHP 7,000              | PHP 63,000           |
| Month 8   | 11                   | PHP 7,500              | PHP 82,500           |
| Month 9   | 13                   | PHP 8,000              | PHP 104,000          |
| Month 10  | 15                   | PHP 8,500              | PHP 127,500          |
| Month 11  | 17                   | PHP 9,000              | PHP 153,000          |
| Month 12  | 19                   | PHP 9,100              | PHP 172,900          |

Illustrative lean monthly operating cost once live

| **Cost bucket**                     | **Monthly estimate** | **Comment**                                                           |
|-------------------------------------|----------------------|-----------------------------------------------------------------------|
| Cloud / database / storage          | PHP 8,000–20,000     | Depends on file volumes and retention rules                           |
| Email, support, admin SaaS          | PHP 3,000–8,000      | Basic tool stack                                                      |
| AI mapping cost                     | PHP 1,000–8,000      | Should stay small because AI assists only new or unusual file formats |
| Contractor / implementation support | PHP 15,000–60,000    | Variable; only add when revenue justifies it                          |
| Founder draw                        | As needed            | Should remain disciplined until recurring revenue is stable           |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Financial discipline rule</strong></p>
<p>Protect gross margin by automating template reuse and exception
handling. If every new customer requires permanent manual cleanup, the
model will break.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

12\. Risks and mitigation

| **Risk**                                          | **Why it matters**                                             | **Mitigation**                                                                              |
|---------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Customers delay because compliance deadline moved | Urgency weakens if the product is sold only as a deadline tool | Sell time saved, error reduction, and cleaner month-end first; readiness is the second hook |
| Too much customization per account                | Implementation cost explodes                                   | Constrain the MVP around templates, presets, and a fixed onboarding scope                   |
| Users expect full accounting or POS replacement   | Wrong-fit deals waste time                                     | Use strict positioning and qualification early in sales calls                               |
| Regulatory interpretation changes                 | Could change requirements or messaging                         | Keep a domain adviser and update templates/rule packs as regulations evolve                 |
| AI makes wrong mapping suggestions                | Data trust collapses fast                                      | Require confirmation, expose confidence, validate after mapping, and keep an audit trail    |

13\. 90-day execution plan

| **Window** | **Primary outcome**           | **Key actions**                                                                                                       |
|------------|-------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Days 1–30  | Define and validate the wedge | Finalize MVP spec, interview target F&B operators, collect sample files, design canonical schema and validation rules |
| Days 31–60 | Build the working MVP         | Implement setup, uploads, mapping, normalization, validation, reconciliation, and export pack                         |
| Days 61–90 | Run live pilots               | Onboard 3–5 pilot accounts, iterate on templates and exception UX, tighten onboarding checklist, confirm pricing      |

14\. Decision summary

> **•** Start with F&B, not all SMEs.
>
> **•** Start with file-based workflows, not complex integrations.
>
> **•** Use AI as mapping assistance, not as autonomous decision-making.
>
> **•** Sell operational control and month-end clarity first; compliance
> readiness is the strong second layer.
>
> **•** Delay becoming an invoice-issuing system until the readiness
> layer and customer base are proven.

Appendix A. Planning assumptions

> **•** All pricing, customer counts, and cost figures in this plan are
> internal planning assumptions based on the product strategy discussed
> so far.
>
> **•** The business target of '3k MRR' is treated as an operating
> target equivalent to roughly PHP 170,000 MRR for planning purposes.
>
> **•** This document is not legal or tax advice.

Appendix B. Source references

> \[1\] Bureau of Internal Revenue, Revenue Regulations No. 11-2025.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2025.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2011-2025.pdf)
>
> \[2\] Bureau of Internal Revenue, Revenue Regulations No. 26-2025.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%2026-2025.pdf)
>
> \[3\] Bureau of Internal Revenue, RR 11-2025 Digest.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2025%20Digest.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2025%20Digest.pdf)
>
> \[4\] Bureau of Internal Revenue procurement documents for EIS
> maintenance and support, 2025–2026.
> [<u>https://bir-cdn.bir.gov.ph/BIR/pdf/PB%202026-11-EIS_merged_compressed.pdf</u>](https://bir-cdn.bir.gov.ph/BIR/pdf/PB%202026-11-EIS_merged_compressed.pdf)
>
> \[5\] Department of Trade and Industry, 2023 Philippine MSME
> Statistics in Brief.
> [<u>https://dtiwebfiles.s3.ap-southeast-1.amazonaws.com/MSME%2BResources/2023%2BPhilippine%2BMSME%2BStatistics%2Bin%2BBrief_as%2Bof%2B22%2BNovember%2B2024.pdf</u>](https://dtiwebfiles.s3.ap-southeast-1.amazonaws.com/MSME%2BResources/2023%2BPhilippine%2BMSME%2BStatistics%2Bin%2BBrief_as%2Bof%2B22%2BNovember%2B2024.pdf)
>
> \[6\] Bureau of Internal Revenue, Revenue Memorandum Order No. 24-2023
> Digest.
> [<u>https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf</u>](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf)
>
> \[7\] Philippine Institute for Development Studies, discussion paper /
> press release on AI adoption in Philippine firms.
> [<u>https://www.pids.gov.ph/details/news/press-releases/ph-businesses-lag-in-ai-adoption-despite-digital-access-pids</u>](https://www.pids.gov.ph/details/news/press-releases/ph-businesses-lag-in-ai-adoption-despite-digital-access-pids)
