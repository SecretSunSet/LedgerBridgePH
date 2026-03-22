# Sample Files

These fixtures are intentionally small. Use them for parser tests, mapping tests, validation tests, and demo data.

## Files
- `pos_transactions_mnl_clean.csv` — baseline POS file
- `grabfood_payouts_w42.csv` — payout file with fee/net fields
- `supplier_invoices_bad_tin.csv` — invalid TIN samples
- `duplicates_pos_batch.csv` — duplicate invoice numbers
- `vat_mismatch_receipts.csv` — VAT mismatch examples

## Usage notes
- Do not treat these as production schemas.
- Preserve them as regression fixtures.
- When parser or rule behavior changes, update tests before changing fixtures.
