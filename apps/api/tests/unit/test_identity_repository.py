import pytest
from sqlalchemy import select

from app.db.models import AuditEventModel
from app.domain.identity import MembershipRole
from app.repositories.identity import SqlAlchemyIdentityRepository

from ..support.database import (
    SEED_ALICE_ID,
    SEED_PRIMARY_BUSINESS_ID,
    create_test_session,
)


def test_create_membership_persists_audit_event() -> None:
    session, engine = create_test_session()
    try:
        repository = SqlAlchemyIdentityRepository(session)

        membership = repository.create_membership(
            business_id=SEED_PRIMARY_BUSINESS_ID,
            auth_subject="lb.dev.audit-test",
            email="audit-test@ledgerbridge.local",
            full_name="Audit Test",
            role=MembershipRole.BOOKKEEPER,
            created_by_user_id=SEED_ALICE_ID,
            actor_role=MembershipRole.TENANT_ADMIN,
            correlation_id="req-audit",
        )

        audit_event = session.execute(
            select(AuditEventModel).where(
                AuditEventModel.object_id == membership.membership.id
            )
        ).scalar_one()

        assert audit_event.event_type == "membership.created"
        assert audit_event.actor_role == MembershipRole.TENANT_ADMIN.value
        assert audit_event.correlation_id == "req-audit"
    finally:
        session.close()
        engine.dispose()


def test_create_membership_rejects_duplicate_subject_within_business() -> None:
    session, engine = create_test_session()
    try:
        repository = SqlAlchemyIdentityRepository(session)

        with pytest.raises(ValueError):
            repository.create_membership(
                business_id=SEED_PRIMARY_BUSINESS_ID,
                auth_subject="lb.dev.bob",
                email="bob@ledgerbridge.local",
                full_name="Bob Viewer",
                role=MembershipRole.BOOKKEEPER,
                created_by_user_id=SEED_ALICE_ID,
                actor_role=MembershipRole.TENANT_ADMIN,
                correlation_id="req-duplicate",
            )
    finally:
        session.close()
        engine.dispose()
