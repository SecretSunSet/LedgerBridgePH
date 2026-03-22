from datetime import datetime
from uuid import UUID

from app.domain.identity import (
    BusinessRecord,
    MembershipRole,
    MembershipView,
    RecordStatus,
    UserRecord,
)
from app.schemas.common import ApiSchema, MetaResponse


class UserResponse(ApiSchema):
    id: UUID
    email: str
    full_name: str | None
    status: RecordStatus

    @classmethod
    def from_record(cls, user: UserRecord) -> "UserResponse":
        return cls(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            status=user.status,
        )


class BusinessSummaryResponse(ApiSchema):
    id: UUID
    legal_name: str
    trade_name: str | None
    timezone: str
    currency_code: str
    status: RecordStatus

    @classmethod
    def from_record(cls, business: BusinessRecord) -> "BusinessSummaryResponse":
        return cls(
            id=business.id,
            legal_name=business.legal_name,
            trade_name=business.trade_name,
            timezone=business.timezone,
            currency_code=business.currency_code,
            status=business.status,
        )


class MembershipResponse(ApiSchema):
    id: UUID
    business_id: UUID
    user_id: UUID
    role: MembershipRole
    status: RecordStatus
    invited_at: datetime | None
    accepted_at: datetime | None
    business: BusinessSummaryResponse | None = None
    user: UserResponse | None = None

    @classmethod
    def from_view(
        cls,
        membership_view: MembershipView,
        *,
        include_business: bool = False,
        include_user: bool = False,
    ) -> "MembershipResponse":
        return cls(
            id=membership_view.membership.id,
            business_id=membership_view.membership.business_id,
            user_id=membership_view.membership.user_id,
            role=membership_view.membership.role,
            status=membership_view.membership.status,
            invited_at=membership_view.membership.invited_at,
            accepted_at=membership_view.membership.accepted_at,
            business=(
                BusinessSummaryResponse.from_record(membership_view.business)
                if include_business
                else None
            ),
            user=(
                UserResponse.from_record(membership_view.user) if include_user else None
            ),
        )


class UserEnvelope(ApiSchema):
    data: UserResponse
    meta: MetaResponse


class MembershipEnvelope(ApiSchema):
    data: MembershipResponse
    meta: MetaResponse


class MembershipListEnvelope(ApiSchema):
    data: list[MembershipResponse]
    meta: MetaResponse


class CreateMembershipRequest(ApiSchema):
    auth_subject: str
    email: str
    full_name: str | None = None
    role: MembershipRole
