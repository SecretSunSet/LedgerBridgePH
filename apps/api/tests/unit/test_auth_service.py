import pytest
from sqlalchemy import select

from app.core.config import Settings
from app.db.models import AppUserModel
from app.domain.identity import AuthClaims
from app.repositories.identity import SqlAlchemyIdentityRepository
from app.services.auth import AuthService, Hs256TokenVerifier, build_token_verifier

from ..support.database import create_test_session


class StubTokenVerifier:
    def __init__(self, claims: AuthClaims) -> None:
        self.claims = claims

    def verify(self, token: str) -> AuthClaims:
        return self.claims


def test_auth_service_creates_local_user_mirror_for_new_subject() -> None:
    session, engine = create_test_session()
    try:
        repository = SqlAlchemyIdentityRepository(session)
        service = AuthService(
            repository=repository,
            token_verifier=StubTokenVerifier(
                AuthClaims(
                    subject="lb.dev.new-user",
                    email="new-user@ledgerbridge.local",
                    full_name="New User",
                )
            ),
        )

        actor = service.authenticate("token")
        persisted_user = session.execute(
            select(AppUserModel).where(AppUserModel.auth_subject == "lb.dev.new-user")
        ).scalar_one()

        assert actor.user.auth_subject == "lb.dev.new-user"
        assert actor.user.email == "new-user@ledgerbridge.local"
        assert actor.user.full_name == "New User"
        assert persisted_user.email == "new-user@ledgerbridge.local"
    finally:
        session.close()
        engine.dispose()


def test_build_token_verifier_uses_local_hs256_in_local_mode() -> None:
    verifier = build_token_verifier(
        verification_mode=Settings().auth_jwt_verification_mode,
        audience="ledgerbridge-api",
        jwt_secret="ledgerbridge-local-dev-secret",
        jwks_url="",
        issuer="",
    )

    assert isinstance(verifier, Hs256TokenVerifier)


def test_build_token_verifier_requires_jwks_url_in_jwks_mode() -> None:
    with pytest.raises(ValueError):
        build_token_verifier(
            verification_mode="jwks",
            audience="ledgerbridge-api",
            jwt_secret="unused",
            jwks_url="",
            issuer="",
        )
