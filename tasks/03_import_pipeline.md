# Task Pack 03 — Upload and Import Pipeline

## Goal
Accept CSV/XLSX uploads and turn them into tracked import batches with parsed rows.

## Deliverables
- source file metadata model
- upload initiation/finalization endpoints
- object storage adapter
- parser service for CSV/XLSX
- parsed row persistence
- batch history endpoints/UI

## Acceptance criteria
- clean sample POS file can be uploaded and parsed
- invalid mime type is rejected
- duplicate retry path is idempotent
- batch state transitions are persisted
