import pytest

from app.core.errors import ApiError
from app.domain.identity import AuthClaims, AuthenticatedActor, MembershipRole
from app.repositories.identity import SqlAlchemyIdentityRepository
from app.services.authorization import WRITE_MEMBERSHIP_ROLES, AuthorizationService

from ..support.database import (
    SEED_BOB_SUBJECT,
    SEED_PRIMARY_BUSINESS_ID,
    SEED_SECONDARY_BUSINESS_ID,
    create_test_session,
)


def test_authorization_service_hides_other_businesses_from_direct_id_guessing() -> None:
    session, engine = create_test_session()
    try:
        repository = SqlAlchemyIdentityRepository(session)
        actor = AuthenticatedActor(
            claims=AuthClaims(
                subject=SEED_BOB_SUBJECT,
                email="bob@ledgerbridge.local",
                full_name="Bob Viewer",
            ),
            user=repository.get_or_create_user_from_claims(
                AuthClaims(
                    subject=SEED_BOB_SUBJECT,
                    email="bob@ledgerbridge.local",
                    full_name="Bob Viewer",
                )
            ),
        )
        service = AuthorizationService(repository=repository)

        with pytest.raises(ApiError) as exc_info:
            service.require_business_access(
                actor=actor,
                business_id=SEED_SECONDARY_BUSINESS_ID,
                allowed_roles=WRITE_MEMBERSHIP_ROLES,
            )

        assert exc_info.value.status_code == 404
        assert exc_info.value.code == "BUSINESS_NOT_FOUND"
    finally:
        session.close()
        engine.dispose()


def test_authorization_service_rejects_write_actions_for_viewer_membership() -> None:
    session, engine = create_test_session()
    try:
        repository = SqlAlchemyIdentityRepository(session)
        actor = AuthenticatedActor(
            claims=AuthClaims(
                subject=SEED_BOB_SUBJECT,
                email="bob@ledgerbridge.local",
                full_name="Bob Viewer",
            ),
            user=repository.get_or_create_user_from_claims(
                AuthClaims(
                    subject=SEED_BOB_SUBJECT,
                    email="bob@ledgerbridge.local",
                    full_name="Bob Viewer",
                )
            ),
        )
        service = AuthorizationService(repository=repository)

        with pytest.raises(ApiError) as exc_info:
            service.require_business_access(
                actor=actor,
                business_id=SEED_PRIMARY_BUSINESS_ID,
                allowed_roles={MembershipRole.TENANT_ADMIN},
            )

        assert exc_info.value.status_code == 403
        assert exc_info.value.code == "FORBIDDEN"
    finally:
        session.close()
        engine.dispose()
