from datetime import UTC, datetime
from typing import Annotated, Protocol
from uuid import UUID, uuid4

from fastapi import Depends
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.models import AppUserModel, AuditEventModel, BusinessModel, MembershipModel
from app.db.session import get_db_session
from app.domain.identity import (
    AuthClaims,
    BusinessRecord,
    MembershipRecord,
    MembershipRole,
    MembershipView,
    RecordStatus,
    UserRecord,
)


class IdentityRepository(Protocol):
    def get_or_create_user_from_claims(self, claims: AuthClaims) -> UserRecord: ...

    def list_memberships_for_user(self, user_id: UUID) -> list[MembershipView]: ...

    def list_memberships_for_business(
        self, business_id: UUID
    ) -> list[MembershipView]: ...

    def get_membership_for_user(
        self, *, user_id: UUID, business_id: UUID
    ) -> MembershipView | None: ...

    def create_membership(
        self,
        *,
        business_id: UUID,
        auth_subject: str,
        email: str,
        full_name: str | None,
        role: MembershipRole | str,
        created_by_user_id: UUID,
        actor_role: MembershipRole | None,
        correlation_id: str | None,
    ) -> MembershipView: ...


class SqlAlchemyIdentityRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_or_create_user_from_claims(self, claims: AuthClaims) -> UserRecord:
        now = datetime.now(UTC)
        user = self.session.execute(
            select(AppUserModel).where(AppUserModel.auth_subject == claims.subject)
        ).scalar_one_or_none()

        if user is None:
            user = AppUserModel(
                id=uuid4(),
                auth_subject=claims.subject,
                email=claims.email or f"{claims.subject}@ledgerbridge.local",
                full_name=claims.full_name,
                status=RecordStatus.ACTIVE.value,
                last_login_at=now,
                created_at=now,
                updated_at=now,
            )
            self.session.add(user)
        else:
            user.email = claims.email or user.email
            user.full_name = claims.full_name or user.full_name
            user.last_login_at = now
            user.updated_at = now

        self.session.commit()
        return self._to_user_record(user)

    def list_memberships_for_user(self, user_id: UUID) -> list[MembershipView]:
        rows = self.session.execute(
            select(MembershipModel, BusinessModel, AppUserModel)
            .join(BusinessModel, MembershipModel.business_id == BusinessModel.id)
            .join(AppUserModel, MembershipModel.user_id == AppUserModel.id)
            .where(
                MembershipModel.user_id == user_id,
                MembershipModel.status != RecordStatus.ARCHIVED.value,
                BusinessModel.status != RecordStatus.ARCHIVED.value,
                AppUserModel.status != RecordStatus.ARCHIVED.value,
            )
            .order_by(func.lower(BusinessModel.legal_name))
        ).all()
        return [self._to_membership_view(*row) for row in rows]

    def list_memberships_for_business(self, business_id: UUID) -> list[MembershipView]:
        rows = self.session.execute(
            select(MembershipModel, BusinessModel, AppUserModel)
            .join(BusinessModel, MembershipModel.business_id == BusinessModel.id)
            .join(AppUserModel, MembershipModel.user_id == AppUserModel.id)
            .where(
                MembershipModel.business_id == business_id,
                MembershipModel.status != RecordStatus.ARCHIVED.value,
                BusinessModel.status != RecordStatus.ARCHIVED.value,
                AppUserModel.status != RecordStatus.ARCHIVED.value,
            )
            .order_by(func.lower(AppUserModel.email))
        ).all()
        return [self._to_membership_view(*row) for row in rows]

    def get_membership_for_user(
        self, *, user_id: UUID, business_id: UUID
    ) -> MembershipView | None:
        row = self.session.execute(
            select(MembershipModel, BusinessModel, AppUserModel)
            .join(BusinessModel, MembershipModel.business_id == BusinessModel.id)
            .join(AppUserModel, MembershipModel.user_id == AppUserModel.id)
            .where(
                MembershipModel.user_id == user_id,
                MembershipModel.business_id == business_id,
                MembershipModel.status == RecordStatus.ACTIVE.value,
                BusinessModel.status == RecordStatus.ACTIVE.value,
                AppUserModel.status == RecordStatus.ACTIVE.value,
            )
        ).one_or_none()
        if row is None:
            return None
        return self._to_membership_view(*row)

    def create_membership(
        self,
        *,
        business_id: UUID,
        auth_subject: str,
        email: str,
        full_name: str | None,
        role: MembershipRole | str,
        created_by_user_id: UUID,
        actor_role: MembershipRole | None,
        correlation_id: str | None,
    ) -> MembershipView:
        now = datetime.now(UTC)
        membership_role = MembershipRole(role)
        business = self.session.get(BusinessModel, business_id)
        if business is None or business.status != RecordStatus.ACTIVE.value:
            raise KeyError(f"Business {business_id} does not exist.")

        try:
            user = self.session.execute(
                select(AppUserModel).where(AppUserModel.auth_subject == auth_subject)
            ).scalar_one_or_none()
            if user is None:
                user = AppUserModel(
                    id=uuid4(),
                    auth_subject=auth_subject,
                    email=email,
                    full_name=full_name,
                    status=RecordStatus.ACTIVE.value,
                    last_login_at=None,
                    created_at=now,
                    updated_at=now,
                )
                self.session.add(user)
                self.session.flush()
            else:
                user.email = email
                user.full_name = full_name
                user.updated_at = now

            existing_membership = self.session.execute(
                select(MembershipModel).where(
                    MembershipModel.business_id == business_id,
                    MembershipModel.user_id == user.id,
                )
            ).scalar_one_or_none()
            if existing_membership is not None:
                raise ValueError(
                    "A membership for that subject already exists "
                    "in the selected business."
                )

            membership = MembershipModel(
                id=uuid4(),
                business_id=business_id,
                user_id=user.id,
                role=membership_role.value,
                status=RecordStatus.ACTIVE.value,
                invited_at=now,
                accepted_at=now,
                created_by=created_by_user_id,
                created_at=now,
                updated_at=now,
            )
            self.session.add(membership)
            self.session.add(
                AuditEventModel(
                    id=uuid4(),
                    business_id=business_id,
                    actor_user_id=created_by_user_id,
                    actor_role=actor_role.value if actor_role is not None else None,
                    event_type="membership.created",
                    object_type="membership",
                    object_id=membership.id,
                    correlation_id=correlation_id,
                    metadata_json={
                        "auth_subject": auth_subject,
                        "email": email,
                        "role": membership_role.value,
                    },
                    occurred_at=now,
                )
            )
            self.session.commit()
        except IntegrityError as exc:
            self.session.rollback()
            raise ValueError(
                "A membership for that subject already exists in the selected business."
            ) from exc
        except Exception:
            self.session.rollback()
            raise

        return self._to_membership_view(membership, business, user)

    def _to_user_record(self, user: AppUserModel) -> UserRecord:
        return UserRecord(
            id=user.id,
            auth_subject=user.auth_subject,
            email=user.email,
            full_name=user.full_name,
            status=RecordStatus(user.status),
            last_login_at=user.last_login_at,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    def _to_business_record(self, business: BusinessModel) -> BusinessRecord:
        return BusinessRecord(
            id=business.id,
            legal_name=business.legal_name,
            trade_name=business.trade_name,
            timezone=business.timezone,
            currency_code=business.currency_code,
            status=RecordStatus(business.status),
            created_at=business.created_at,
            updated_at=business.updated_at,
        )

    def _to_membership_record(self, membership: MembershipModel) -> MembershipRecord:
        return MembershipRecord(
            id=membership.id,
            business_id=membership.business_id,
            user_id=membership.user_id,
            role=MembershipRole(membership.role),
            status=RecordStatus(membership.status),
            invited_at=membership.invited_at,
            accepted_at=membership.accepted_at,
            created_by_user_id=membership.created_by,
            created_at=membership.created_at,
            updated_at=membership.updated_at,
        )

    def _to_membership_view(
        self,
        membership: MembershipModel,
        business: BusinessModel,
        user: AppUserModel,
    ) -> MembershipView:
        return MembershipView(
            membership=self._to_membership_record(membership),
            business=self._to_business_record(business),
            user=self._to_user_record(user),
        )


DatabaseSessionDependency = Annotated[Session, Depends(get_db_session)]


def get_identity_repository(
    session: DatabaseSessionDependency,
) -> IdentityRepository:
    return SqlAlchemyIdentityRepository(session)
