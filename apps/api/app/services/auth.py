from functools import lru_cache
from typing import Annotated, Protocol

import jwt
from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import InvalidTokenError, PyJWKClient, PyJWKClientError

from app.api.http import get_request_id
from app.core.config import Settings, get_settings
from app.core.errors import ApiError
from app.domain.identity import AuthClaims, AuthenticatedActor, RecordStatus
from app.repositories.identity import IdentityRepository, get_identity_repository

http_bearer = HTTPBearer(auto_error=False)


class TokenVerifier(Protocol):
    def verify(self, token: str) -> AuthClaims: ...


def _auth_invalid(message: str) -> ApiError:
    return ApiError(
        401,
        "AUTH_INVALID",
        message,
        headers={"WWW-Authenticate": "Bearer"},
    )


def _build_claims(payload: dict[str, object]) -> AuthClaims:
    subject = payload.get("sub")
    if not isinstance(subject, str) or not subject.strip():
        raise _auth_invalid("Bearer token subject is missing.")

    email = payload.get("email")
    full_name = payload.get("name") or payload.get("full_name")
    return AuthClaims(
        subject=subject,
        email=email if isinstance(email, str) else None,
        full_name=full_name if isinstance(full_name, str) else None,
    )


class Hs256TokenVerifier:
    def __init__(self, *, secret: str, audience: str, issuer: str | None) -> None:
        self.secret = secret
        self.audience = audience
        self.issuer = issuer

    def verify(self, token: str) -> AuthClaims:
        try:
            payload = jwt.decode(
                token,
                self.secret,
                algorithms=["HS256"],
                audience=self.audience,
                issuer=self.issuer or None,
                options={"require": ["sub", "aud"]},
            )
        except InvalidTokenError as exc:
            raise _auth_invalid("Bearer token is invalid.") from exc

        return _build_claims(payload)


class JwksTokenVerifier:
    def __init__(self, *, jwks_url: str, audience: str, issuer: str | None) -> None:
        self.jwks_client = PyJWKClient(jwks_url)
        self.audience = audience
        self.issuer = issuer

    def verify(self, token: str) -> AuthClaims:
        try:
            signing_key = self.jwks_client.get_signing_key_from_jwt(token)
            payload = jwt.decode(
                token,
                signing_key.key,
                algorithms=["RS256"],
                audience=self.audience,
                issuer=self.issuer or None,
                options={"require": ["sub", "aud"]},
            )
        except (InvalidTokenError, PyJWKClientError) as exc:
            raise _auth_invalid("Bearer token is invalid.") from exc

        return _build_claims(payload)


class AuthService:
    def __init__(
        self,
        *,
        repository: IdentityRepository,
        token_verifier: TokenVerifier,
    ) -> None:
        self.repository = repository
        self.token_verifier = token_verifier

    def authenticate(self, token: str) -> AuthenticatedActor:
        claims = self.token_verifier.verify(token)
        user = self.repository.get_or_create_user_from_claims(claims)
        if user.status != RecordStatus.ACTIVE:
            raise ApiError(
                403,
                "USER_INACTIVE",
                "The current user is inactive.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return AuthenticatedActor(claims=claims, user=user)


@lru_cache(maxsize=4)
def build_token_verifier(
    verification_mode: str,
    audience: str,
    jwt_secret: str,
    jwks_url: str,
    issuer: str,
) -> TokenVerifier:
    if verification_mode == "jwks":
        if not jwks_url:
            raise ValueError(
                "AUTH_JWKS_URL must be set when JWT verification uses JWKS."
            )
        return JwksTokenVerifier(
            jwks_url=jwks_url,
            audience=audience,
            issuer=issuer or None,
        )

    return Hs256TokenVerifier(
        secret=jwt_secret,
        audience=audience,
        issuer=issuer or None,
    )


def get_token_verifier(settings: Settings) -> TokenVerifier:
    return build_token_verifier(
        verification_mode=settings.auth_jwt_verification_mode,
        audience=settings.auth_audience,
        jwt_secret=settings.auth_jwt_secret,
        jwks_url=settings.auth_jwks_url,
        issuer=settings.auth_issuer,
    )


SettingsDependency = Annotated[Settings, Depends(get_settings)]
IdentityRepositoryDependency = Annotated[
    IdentityRepository, Depends(get_identity_repository)
]
CredentialsDependency = Annotated[
    HTTPAuthorizationCredentials | None,
    Depends(http_bearer),
]


async def get_auth_service(
    settings: SettingsDependency,
    repository: IdentityRepositoryDependency,
) -> AuthService:
    return AuthService(
        repository=repository,
        token_verifier=get_token_verifier(settings),
    )


AuthServiceDependency = Annotated[AuthService, Depends(get_auth_service)]


async def get_current_actor(
    request: Request,
    credentials: CredentialsDependency,
    auth_service: AuthServiceDependency,
) -> AuthenticatedActor:
    if credentials is None:
        raise ApiError(
            401,
            "AUTH_REQUIRED",
            "Bearer authentication is required.",
            details={"requestId": get_request_id(request)},
            headers={"WWW-Authenticate": "Bearer"},
        )

    actor = auth_service.authenticate(credentials.credentials)
    request.state.actor = actor
    return actor
