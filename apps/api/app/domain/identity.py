from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from uuid import UUID


class RecordStatus(StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"


class MembershipRole(StrEnum):
    TENANT_ADMIN = "tenant_admin"
    FINANCE_MANAGER = "finance_manager"
    BOOKKEEPER = "bookkeeper"
    APPROVER = "approver"
    VIEWER = "viewer"
    SUPPORT_ADMIN = "support_admin"


@dataclass(frozen=True, slots=True)
class AuthClaims:
    subject: str
    email: str | None
    full_name: str | None


@dataclass(frozen=True, slots=True)
class UserRecord:
    id: UUID
    auth_subject: str
    email: str
    full_name: str | None
    status: RecordStatus
    last_login_at: datetime | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class BusinessRecord:
    id: UUID
    legal_name: str
    trade_name: str | None
    timezone: str
    currency_code: str
    status: RecordStatus
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class MembershipRecord:
    id: UUID
    business_id: UUID
    user_id: UUID
    role: MembershipRole
    status: RecordStatus
    invited_at: datetime | None
    accepted_at: datetime | None
    created_by_user_id: UUID | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True, slots=True)
class MembershipView:
    membership: MembershipRecord
    business: BusinessRecord
    user: UserRecord


@dataclass(frozen=True, slots=True)
class AuthenticatedActor:
    claims: AuthClaims
    user: UserRecord


@dataclass(frozen=True, slots=True)
class BusinessAccess:
    actor: AuthenticatedActor
    business: BusinessRecord
    membership: MembershipRecord
