INSERT INTO app_users (
  id,
  auth_subject,
  email,
  full_name,
  status,
  created_at,
  updated_at
)
VALUES
  (
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    'lb.dev.alice',
    'alice@ledgerbridge.local',
    'Alice Admin',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    'lb.dev.bob',
    'bob@ledgerbridge.local',
    'Bob Viewer',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    'cccccccc-cccc-cccc-cccc-cccccccccccc',
    'lb.dev.carla',
    'carla@ledgerbridge.local',
    'Carla Finance',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    'dddddddd-dddd-dddd-dddd-dddddddddddd',
    'lb.dev.ivan',
    'ivan@ledgerbridge.local',
    'Ivan Inactive',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  )
ON CONFLICT (auth_subject) DO UPDATE
SET
  email = EXCLUDED.email,
  full_name = EXCLUDED.full_name,
  status = EXCLUDED.status,
  updated_at = EXCLUDED.updated_at;

INSERT INTO businesses (
  id,
  legal_name,
  trade_name,
  timezone,
  currency_code,
  status,
  created_by,
  updated_by,
  created_at,
  updated_at
)
VALUES
  (
    '11111111-1111-1111-1111-111111111111',
    'Narra Kitchen Group Inc.',
    'Narra Kitchen Group',
    'Asia/Manila',
    'PHP',
    'active',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    '22222222-2222-2222-2222-222222222222',
    'Sampaguita Dining Co.',
    'Sampaguita Dining',
    'Asia/Manila',
    'PHP',
    'active',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  )
ON CONFLICT (id) DO UPDATE
SET
  legal_name = EXCLUDED.legal_name,
  trade_name = EXCLUDED.trade_name,
  timezone = EXCLUDED.timezone,
  currency_code = EXCLUDED.currency_code,
  status = EXCLUDED.status,
  updated_by = EXCLUDED.updated_by,
  updated_at = EXCLUDED.updated_at;

INSERT INTO memberships (
  id,
  business_id,
  user_id,
  role,
  status,
  invited_at,
  accepted_at,
  created_by,
  created_at,
  updated_at
)
VALUES
  (
    '10000000-0000-0000-0000-000000000001',
    '11111111-1111-1111-1111-111111111111',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    'tenant_admin',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    '10000000-0000-0000-0000-000000000002',
    '22222222-2222-2222-2222-222222222222',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    'viewer',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    '10000000-0000-0000-0000-000000000003',
    '11111111-1111-1111-1111-111111111111',
    'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb',
    'viewer',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    '10000000-0000-0000-0000-000000000004',
    '11111111-1111-1111-1111-111111111111',
    'cccccccc-cccc-cccc-cccc-cccccccccccc',
    'finance_manager',
    'active',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  ),
  (
    '10000000-0000-0000-0000-000000000005',
    '11111111-1111-1111-1111-111111111111',
    'dddddddd-dddd-dddd-dddd-dddddddddddd',
    'bookkeeper',
    'inactive',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    NULL,
    'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa',
    TIMESTAMPTZ '2026-03-22 00:00:00+00',
    TIMESTAMPTZ '2026-03-22 00:00:00+00'
  )
ON CONFLICT (business_id, user_id) DO UPDATE
SET
  role = EXCLUDED.role,
  status = EXCLUDED.status,
  invited_at = EXCLUDED.invited_at,
  accepted_at = EXCLUDED.accepted_at,
  created_by = EXCLUDED.created_by,
  updated_at = EXCLUDED.updated_at;
