import asyncio
from collections.abc import Generator

import jwt
import pytest
from httpx import ASGITransport, AsyncClient, Response
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.db.session import get_db_session
from app.main import app

from ..support.database import (
    SEED_ALICE_SUBJECT,
    SEED_BOB_SUBJECT,
    SEED_PRIMARY_BUSINESS_ID,
    SEED_SECONDARY_BUSINESS_ID,
    create_test_session,
)

TEST_AUTH_SECRET = "integration-test-secret-for-task-pack-01"


def create_access_token(
    *,
    subject: str,
    email: str,
    full_name: str,
    secret: str = TEST_AUTH_SECRET,
    audience: str = "ledgerbridge-api",
) -> str:
    return jwt.encode(
        {
            "sub": subject,
            "email": email,
            "name": full_name,
            "aud": audience,
        },
        secret,
        algorithm="HS256",
    )


@pytest.fixture(autouse=True)
def clear_dependency_overrides() -> Generator[None, None, None]:
    app.dependency_overrides.clear()
    yield
    app.dependency_overrides.clear()


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    session, engine = create_test_session()
    try:
        yield session
    finally:
        session.close()
        engine.dispose()


@pytest.fixture(autouse=True)
def override_dependencies(db_session: Session) -> Generator[None, None, None]:
    async def override_settings() -> Settings:
        return Settings(
            app_name="ledgerbridge-api",
            app_version="0.1.0",
            app_debug=True,
            auth_jwt_verification_mode="local_hs256",
            auth_jwt_secret=TEST_AUTH_SECRET,
            auth_audience="ledgerbridge-api",
        )

    def override_db_session() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_settings] = override_settings
    app.dependency_overrides[get_db_session] = override_db_session
    yield


async def get_response(
    method: str,
    path: str,
    *,
    token: str | None = None,
    json_body: dict[str, object] | None = None,
) -> Response:
    headers: dict[str, str] = {}
    if token is not None:
        headers["Authorization"] = f"Bearer {token}"

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        return await client.request(method, path, headers=headers, json=json_body)


def test_me_requires_bearer_authentication() -> None:
    response = asyncio.run(get_response("GET", "/v1/me"))

    payload = response.json()

    assert response.status_code == 401
    assert payload["error"]["code"] == "AUTH_REQUIRED"


def test_authenticated_user_can_list_own_memberships() -> None:
    token = create_access_token(
        subject=SEED_ALICE_SUBJECT,
        email="alice@ledgerbridge.local",
        full_name="Alice Admin",
    )

    response = asyncio.run(get_response("GET", "/v1/me/memberships", token=token))

    payload = response.json()

    assert response.status_code == 200
    assert len(payload["data"]) == 2
    assert {item["businessId"] for item in payload["data"]} == {
        str(SEED_PRIMARY_BUSINESS_ID),
        str(SEED_SECONDARY_BUSINESS_ID),
    }


def test_cross_tenant_business_access_is_hidden() -> None:
    token = create_access_token(
        subject=SEED_BOB_SUBJECT,
        email="bob@ledgerbridge.local",
        full_name="Bob Viewer",
    )

    response = asyncio.run(
        get_response(
            "GET",
            f"/v1/businesses/{SEED_SECONDARY_BUSINESS_ID}/memberships",
            token=token,
        )
    )

    payload = response.json()

    assert response.status_code == 404
    assert payload["error"]["code"] == "BUSINESS_NOT_FOUND"


def test_viewer_role_cannot_create_membership() -> None:
    token = create_access_token(
        subject=SEED_BOB_SUBJECT,
        email="bob@ledgerbridge.local",
        full_name="Bob Viewer",
    )

    response = asyncio.run(
        get_response(
            "POST",
            f"/v1/businesses/{SEED_PRIMARY_BUSINESS_ID}/memberships",
            token=token,
            json_body={
                "authSubject": "lb.dev.new-bookkeeper",
                "email": "new-bookkeeper@ledgerbridge.local",
                "fullName": "New Bookkeeper",
                "role": "bookkeeper",
            },
        )
    )

    payload = response.json()

    assert response.status_code == 403
    assert payload["error"]["code"] == "FORBIDDEN"


def test_tenant_admin_can_create_membership() -> None:
    token = create_access_token(
        subject=SEED_ALICE_SUBJECT,
        email="alice@ledgerbridge.local",
        full_name="Alice Admin",
    )

    response = asyncio.run(
        get_response(
            "POST",
            f"/v1/businesses/{SEED_PRIMARY_BUSINESS_ID}/memberships",
            token=token,
            json_body={
                "authSubject": "lb.dev.new-bookkeeper",
                "email": "new-bookkeeper@ledgerbridge.local",
                "fullName": "New Bookkeeper",
                "role": "bookkeeper",
            },
        )
    )

    payload = response.json()

    assert response.status_code == 201
    assert payload["data"]["role"] == "bookkeeper"
    assert payload["data"]["businessId"] == str(SEED_PRIMARY_BUSINESS_ID)
    assert payload["data"]["user"]["email"] == "new-bookkeeper@ledgerbridge.local"
