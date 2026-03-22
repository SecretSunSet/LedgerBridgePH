-- LedgerBridge PH
-- Initial PostgreSQL schema for MVP v1
-- Version: 1.0
-- Date: 2026-03-22

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- =========================================================
-- ENUMS
-- =========================================================

CREATE TYPE membership_role AS ENUM ('tenant_admin','finance_manager','bookkeeper','approver','viewer','support_admin');
CREATE TYPE record_status AS ENUM ('active','inactive','archived');
CREATE TYPE source_kind AS ENUM ('pos_export','delivery_report','spreadsheet_summary','accounting_export','manual_sales_file','other');
CREATE TYPE close_state AS ENUM ('open','ready_for_review','pending_approver','approved','locked','closed','reopened');
CREATE TYPE file_status AS ENUM ('registered','uploaded','failed','deleted');
CREATE TYPE import_state AS ENUM ('created','uploaded','parsing','parsed','mapping_required','mapping_confirmed','normalizing','normalized','validating','validated','failed','archived');
CREATE TYPE template_state AS ENUM ('draft','active','superseded','archived');
CREATE TYPE rule_run_type AS ENUM ('validation','reconciliation','close_check');
CREATE TYPE result_severity AS ENUM ('info','warning','blocking');
CREATE TYPE reconciliation_state AS ENUM ('draft','queued','running','completed','failed','submitted_for_approval','approved','reopened');
CREATE TYPE issue_state AS ENUM ('open','in_review','resolved','approved_exception','ignored','reopened');
CREATE TYPE issue_severity AS ENUM ('warning','blocking');
CREATE TYPE approval_parent_type AS ENUM ('exception_issue','reconciliation_run','reporting_period');
CREATE TYPE approval_state AS ENUM ('pending','approved','rejected','cancelled');
CREATE TYPE export_type AS ENUM ('clean_transaction_export','reconciliation_summary','exception_log','accountant_pack','bir_ready_pack','audit_trail_export');
CREATE TYPE export_state AS ENUM ('queued','generating','ready','failed','expired');
CREATE TYPE notification_type AS ENUM ('import_failed','mapping_required','issues_detected','approval_requested','approval_decided','period_close_ready','export_ready');
CREATE TYPE notification_status AS ENUM ('pending','sent','read','dismissed','failed');
CREATE TYPE note_parent_type AS ENUM ('import_batch','exception_issue','reconciliation_run','reporting_period');
CREATE TYPE link_target_type AS ENUM ('normalized_record','validation_result','reconciliation_item','import_batch','parsed_row');

-- =========================================================
-- BASE TABLES
-- =========================================================

CREATE TABLE app_users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  auth_subject TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL,
  full_name TEXT,
  status record_status NOT NULL DEFAULT 'active',
  last_login_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE businesses (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  legal_name TEXT NOT NULL,
  trade_name TEXT,
  tin TEXT,
  registered_address TEXT,
  timezone TEXT NOT NULL DEFAULT 'Asia/Manila',
  currency_code CHAR(3) NOT NULL DEFAULT 'PHP',
  fiscal_year_start_month SMALLINT NOT NULL DEFAULT 1 CHECK (fiscal_year_start_month BETWEEN 1 AND 12),
  reconciliation_cadence TEXT NOT NULL DEFAULT 'daily',
  status record_status NOT NULL DEFAULT 'active',
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE memberships (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES app_users(id) ON DELETE CASCADE,
  role membership_role NOT NULL,
  status record_status NOT NULL DEFAULT 'active',
  invited_at TIMESTAMPTZ,
  accepted_at TIMESTAMPTZ,
  created_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (business_id, user_id)
);

CREATE TABLE branches (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  code TEXT NOT NULL,
  name TEXT NOT NULL,
  region TEXT,
  status record_status NOT NULL DEFAULT 'active',
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (business_id, code)
);

CREATE TABLE channels (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  channel_type TEXT NOT NULL DEFAULT 'general',
  status record_status NOT NULL DEFAULT 'active',
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE source_definitions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  kind source_kind NOT NULL,
  name TEXT NOT NULL,
  branch_id UUID REFERENCES branches(id) ON DELETE SET NULL,
  channel_id UUID REFERENCES channels(id) ON DELETE SET NULL,
  default_mapping_template_id UUID,
  status record_status NOT NULL DEFAULT 'active',
  config_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE reporting_periods (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  label TEXT NOT NULL,
  start_date DATE NOT NULL,
  end_date DATE NOT NULL,
  close_state close_state NOT NULL DEFAULT 'open',
  threshold_variance_pct NUMERIC(9,4) NOT NULL DEFAULT 0.5000,
  summary_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CHECK (end_date >= start_date),
  UNIQUE (business_id, start_date, end_date)
);

CREATE TABLE period_close_checks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE CASCADE,
  check_code TEXT NOT NULL,
  check_label TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('pending','passed','failed','not_applicable')),
  details_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  evaluated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (reporting_period_id, check_code)
);

CREATE TABLE source_files (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  storage_key TEXT NOT NULL UNIQUE,
  filename TEXT NOT NULL,
  mime_type TEXT,
  byte_size BIGINT,
  checksum_sha256 TEXT NOT NULL,
  status file_status NOT NULL DEFAULT 'registered',
  uploaded_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE import_batches (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  source_file_id UUID NOT NULL REFERENCES source_files(id) ON DELETE RESTRICT,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  source_definition_id UUID REFERENCES source_definitions(id) ON DELETE SET NULL,
  source_type source_kind NOT NULL,
  batch_name TEXT,
  state import_state NOT NULL DEFAULT 'created',
  parser_name TEXT,
  parse_summary JSONB NOT NULL DEFAULT '{}'::jsonb,
  failure_reason TEXT,
  initiated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE batch_state_history (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  import_batch_id UUID NOT NULL REFERENCES import_batches(id) ON DELETE CASCADE,
  from_state import_state,
  to_state import_state NOT NULL,
  changed_by UUID REFERENCES app_users(id),
  reason TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE parsed_rows (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  import_batch_id UUID NOT NULL REFERENCES import_batches(id) ON DELETE CASCADE,
  row_number INTEGER NOT NULL,
  row_hash TEXT NOT NULL,
  row_json JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (import_batch_id, row_number)
);

CREATE TABLE mapping_templates (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  source_type source_kind NOT NULL,
  template_name TEXT NOT NULL,
  state template_state NOT NULL DEFAULT 'draft',
  created_by UUID REFERENCES app_users(id),
  updated_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (business_id, source_type, template_name)
);

CREATE TABLE mapping_template_versions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  mapping_template_id UUID NOT NULL REFERENCES mapping_templates(id) ON DELETE CASCADE,
  version_no INTEGER NOT NULL,
  state template_state NOT NULL DEFAULT 'draft',
  ai_model_hint TEXT,
  source_signature JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (mapping_template_id, version_no)
);

CREATE TABLE mapping_decisions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  mapping_template_version_id UUID NOT NULL REFERENCES mapping_template_versions(id) ON DELETE CASCADE,
  source_column TEXT NOT NULL,
  canonical_field TEXT NOT NULL,
  transform_type TEXT,
  transform_config JSONB NOT NULL DEFAULT '{}'::jsonb,
  confidence_score NUMERIC(5,2),
  source_of_truth TEXT NOT NULL CHECK (source_of_truth IN ('rules','ai_suggestion','user_confirmed')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (mapping_template_version_id, source_column)
);

CREATE TABLE normalized_records (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  import_batch_id UUID NOT NULL REFERENCES import_batches(id) ON DELETE RESTRICT,
  source_file_id UUID NOT NULL REFERENCES source_files(id) ON DELETE RESTRICT,
  branch_id UUID REFERENCES branches(id) ON DELETE SET NULL,
  channel_id UUID REFERENCES channels(id) ON DELETE SET NULL,
  record_type TEXT NOT NULL DEFAULT 'sale',
  transaction_date DATE NOT NULL,
  document_number TEXT,
  external_reference TEXT,
  customer_name TEXT,
  customer_tin TEXT,
  gross_amount NUMERIC(18,2),
  discount_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
  vat_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
  net_amount NUMERIC(18,2),
  payment_method TEXT,
  currency_code CHAR(3) NOT NULL DEFAULT 'PHP',
  status TEXT NOT NULL DEFAULT 'posted',
  is_void BOOLEAN NOT NULL DEFAULT FALSE,
  is_refund BOOLEAN NOT NULL DEFAULT FALSE,
  source_row_number INTEGER NOT NULL,
  source_row_hash TEXT NOT NULL,
  raw_snapshot JSONB NOT NULL DEFAULT '{}'::jsonb,
  normalized_hash TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (business_id, import_batch_id, source_row_number),
  UNIQUE (business_id, normalized_hash)
);

CREATE TABLE rule_runs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID REFERENCES reporting_periods(id) ON DELETE CASCADE,
  import_batch_id UUID REFERENCES import_batches(id) ON DELETE SET NULL,
  run_type rule_run_type NOT NULL,
  rule_pack_version TEXT NOT NULL,
  started_by UUID REFERENCES app_users(id),
  status TEXT NOT NULL CHECK (status IN ('queued','running','completed','failed')),
  summary_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  started_at TIMESTAMPTZ,
  completed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE validation_results (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  rule_run_id UUID NOT NULL REFERENCES rule_runs(id) ON DELETE CASCADE,
  import_batch_id UUID REFERENCES import_batches(id) ON DELETE SET NULL,
  record_id UUID REFERENCES normalized_records(id) ON DELETE CASCADE,
  rule_code TEXT NOT NULL,
  rule_label TEXT NOT NULL,
  severity result_severity NOT NULL,
  result_status TEXT NOT NULL CHECK (result_status IN ('pass','fail','warning')),
  message TEXT NOT NULL,
  details_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE reconciliation_runs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  state reconciliation_state NOT NULL DEFAULT 'draft',
  run_version INTEGER NOT NULL DEFAULT 1,
  summary_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_by UUID REFERENCES app_users(id),
  approved_by UUID REFERENCES app_users(id),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (business_id, reporting_period_id, run_version)
);

CREATE TABLE reconciliation_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reconciliation_run_id UUID NOT NULL REFERENCES reconciliation_runs(id) ON DELETE CASCADE,
  branch_id UUID REFERENCES branches(id) ON DELETE SET NULL,
  metric_code TEXT NOT NULL,
  metric_label TEXT NOT NULL,
  expected_value NUMERIC(18,2),
  actual_value NUMERIC(18,2),
  variance_amount NUMERIC(18,2),
  variance_pct NUMERIC(9,4),
  severity result_severity NOT NULL DEFAULT 'info',
  status TEXT NOT NULL CHECK (status IN ('matched','warning','unresolved','resolved')),
  details_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE reconciliation_links (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  reconciliation_item_id UUID NOT NULL REFERENCES reconciliation_items(id) ON DELETE CASCADE,
  target_type link_target_type NOT NULL,
  target_id UUID NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE exception_issues (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  issue_type TEXT NOT NULL,
  severity issue_severity NOT NULL,
  state issue_state NOT NULL DEFAULT 'open',
  title TEXT NOT NULL,
  description TEXT NOT NULL,
  branch_id UUID REFERENCES branches(id) ON DELETE SET NULL,
  import_batch_id UUID REFERENCES import_batches(id) ON DELETE SET NULL,
  owner_user_id UUID REFERENCES app_users(id) ON DELETE SET NULL,
  opened_by UUID REFERENCES app_users(id) ON DELETE SET NULL,
  resolution_reason TEXT,
  due_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE exception_links (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  issue_id UUID NOT NULL REFERENCES exception_issues(id) ON DELETE CASCADE,
  target_type link_target_type NOT NULL,
  target_id UUID NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE issue_actions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  issue_id UUID NOT NULL REFERENCES exception_issues(id) ON DELETE CASCADE,
  action_type TEXT NOT NULL CHECK (action_type IN ('open','assign','review','resolve','approve_exception','ignore','reopen','comment')),
  actor_user_id UUID REFERENCES app_users(id) ON DELETE SET NULL,
  details_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE notes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  parent_type note_parent_type NOT NULL,
  parent_id UUID NOT NULL,
  author_user_id UUID REFERENCES app_users(id) ON DELETE SET NULL,
  body TEXT NOT NULL,
  visibility TEXT NOT NULL DEFAULT 'internal' CHECK (visibility IN ('internal','customer_visible')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE approval_steps (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  parent_type approval_parent_type NOT NULL,
  parent_id UUID NOT NULL,
  approver_user_id UUID NOT NULL REFERENCES app_users(id) ON DELETE RESTRICT,
  state approval_state NOT NULL DEFAULT 'pending',
  step_order INTEGER NOT NULL DEFAULT 1,
  required BOOLEAN NOT NULL DEFAULT TRUE,
  decision_note TEXT,
  decided_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE export_packs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  reporting_period_id UUID NOT NULL REFERENCES reporting_periods(id) ON DELETE RESTRICT,
  type export_type NOT NULL,
  state export_state NOT NULL DEFAULT 'queued',
  filename TEXT,
  storage_key TEXT,
  generated_by UUID REFERENCES app_users(id),
  summary_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  expires_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE audit_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID REFERENCES businesses(id) ON DELETE CASCADE,
  actor_user_id UUID REFERENCES app_users(id) ON DELETE SET NULL,
  actor_role membership_role,
  event_type TEXT NOT NULL,
  object_type TEXT NOT NULL,
  object_id UUID,
  correlation_id TEXT,
  metadata_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE job_runs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID REFERENCES businesses(id) ON DELETE CASCADE,
  job_type TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('queued','running','completed','failed','cancelled')),
  correlation_id TEXT,
  target_type TEXT,
  target_id UUID,
  attempts INTEGER NOT NULL DEFAULT 0,
  max_attempts INTEGER NOT NULL DEFAULT 3,
  error_message TEXT,
  payload_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  started_at TIMESTAMPTZ,
  finished_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE notifications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id UUID NOT NULL REFERENCES businesses(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES app_users(id) ON DELETE CASCADE,
  type notification_type NOT NULL,
  status notification_status NOT NULL DEFAULT 'pending',
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  action_url TEXT,
  metadata_json JSONB NOT NULL DEFAULT '{}'::jsonb,
  sent_at TIMESTAMPTZ,
  read_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- =========================================================
-- FOREIGN KEY PATCHES
-- =========================================================

ALTER TABLE source_definitions
  ADD CONSTRAINT fk_source_definitions_default_mapping_template
  FOREIGN KEY (default_mapping_template_id) REFERENCES mapping_templates(id) ON DELETE SET NULL;

-- =========================================================
-- INDEXES
-- =========================================================

CREATE INDEX idx_memberships_user_status ON memberships(user_id, status);
CREATE INDEX idx_branches_business_status ON branches(business_id, status);
CREATE INDEX idx_channels_business_status ON channels(business_id, status);
CREATE INDEX idx_reporting_periods_business_state ON reporting_periods(business_id, close_state);
CREATE INDEX idx_source_files_business_created ON source_files(business_id, created_at DESC);
CREATE INDEX idx_source_files_business_checksum ON source_files(business_id, checksum_sha256);
CREATE INDEX idx_import_batches_period_state ON import_batches(business_id, reporting_period_id, state);
CREATE INDEX idx_import_batches_type_created ON import_batches(business_id, source_type, created_at DESC);
CREATE INDEX idx_batch_state_history_batch_created ON batch_state_history(import_batch_id, created_at DESC);
CREATE INDEX idx_parsed_rows_batch_hash ON parsed_rows(import_batch_id, row_hash);
CREATE INDEX idx_mapping_templates_business_type_state ON mapping_templates(business_id, source_type, state);
CREATE INDEX idx_mapping_template_versions_template_state ON mapping_template_versions(mapping_template_id, state);
CREATE INDEX idx_normalized_records_period_branch ON normalized_records(business_id, reporting_period_id, branch_id);
CREATE INDEX idx_normalized_records_txn_date ON normalized_records(business_id, transaction_date);
CREATE INDEX idx_normalized_records_docnum ON normalized_records(business_id, document_number);
CREATE INDEX idx_validation_results_period_severity ON validation_results(business_id, reporting_period_id, severity);
CREATE INDEX idx_validation_results_record ON validation_results(record_id);
CREATE INDEX idx_reconciliation_runs_period_created ON reconciliation_runs(business_id, reporting_period_id, created_at DESC);
CREATE INDEX idx_reconciliation_items_run_branch ON reconciliation_items(reconciliation_run_id, branch_id);
CREATE INDEX idx_exception_issues_state_severity ON exception_issues(business_id, state, severity);
CREATE INDEX idx_exception_issues_period_state ON exception_issues(business_id, reporting_period_id, state);
CREATE INDEX idx_exception_issues_owner_state ON exception_issues(owner_user_id, state);
CREATE INDEX idx_approval_steps_parent ON approval_steps(business_id, parent_type, parent_id);
CREATE INDEX idx_export_packs_period_type ON export_packs(business_id, reporting_period_id, type);
CREATE INDEX idx_audit_events_business_occurred ON audit_events(business_id, occurred_at DESC);
CREATE INDEX idx_audit_events_object ON audit_events(object_type, object_id);
CREATE INDEX idx_job_runs_type_status_created ON job_runs(job_type, status, created_at DESC);
CREATE INDEX idx_job_runs_correlation ON job_runs(correlation_id);
CREATE INDEX idx_notifications_user_status ON notifications(user_id, status, created_at DESC);

-- =========================================================
-- OPTIONAL COMMON VIEWS
-- =========================================================

CREATE OR REPLACE VIEW v_period_issue_summary AS
SELECT
  reporting_period_id,
  business_id,
  COUNT(*) FILTER (WHERE state IN ('open','in_review','reopened')) AS open_issues,
  COUNT(*) FILTER (WHERE severity = 'blocking' AND state IN ('open','in_review','reopened')) AS blocking_issues,
  COUNT(*) FILTER (WHERE state = 'resolved') AS resolved_issues
FROM exception_issues
GROUP BY reporting_period_id, business_id;

CREATE OR REPLACE VIEW v_branch_health_summary AS
SELECT
  nr.business_id,
  nr.reporting_period_id,
  nr.branch_id,
  COUNT(*) AS record_count,
  COALESCE(SUM(CASE WHEN ei.state IN ('open','in_review','reopened') THEN 1 ELSE 0 END), 0) AS open_issue_count
FROM normalized_records nr
LEFT JOIN exception_links el
  ON el.target_type = 'normalized_record' AND el.target_id = nr.id
LEFT JOIN exception_issues ei
  ON ei.id = el.issue_id
GROUP BY nr.business_id, nr.reporting_period_id, nr.branch_id;