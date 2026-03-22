from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.models import AppUserModel, Base, BusinessModel, MembershipModel

SEED_PRIMARY_BUSINESS_ID = UUID("11111111-1111-1111-1111-111111111111")
SEED_SECONDARY_BUSINESS_ID = UUID("22222222-2222-2222-2222-222222222222")

SEED_ALICE_ID = UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
SEED_BOB_ID = UUID("bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb")
SEED_CARLA_ID = UUID("cccccccc-cccc-cccc-cccc-cccccccccccc")
SEED_IVAN_ID = UUID("dddddddd-dddd-dddd-dddd-dddddddddddd")

SEED_ALICE_SUBJECT = "lb.dev.alice"
SEED_BOB_SUBJECT = "lb.dev.bob"
SEED_CARLA_SUBJECT = "lb.dev.carla"
SEED_IVAN_SUBJECT = "lb.dev.ivan"

SEEDED_AT = datetime(2026, 3, 22, 0, 0, tzinfo=UTC)


def create_test_session() -> tuple[Session, Engine]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    session = session_factory()
    seed_identity_data(session)
    return session, engine


def seed_identity_data(session: Session) -> None:
    session.add_all(
        [
            AppUserModel(
                id=SEED_ALICE_ID,
                auth_subject=SEED_ALICE_SUBJECT,
                email="alice@ledgerbridge.local",
                full_name="Alice Admin",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            AppUserModel(
                id=SEED_BOB_ID,
                auth_subject=SEED_BOB_SUBJECT,
                email="bob@ledgerbridge.local",
                full_name="Bob Viewer",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            AppUserModel(
                id=SEED_CARLA_ID,
                auth_subject=SEED_CARLA_SUBJECT,
                email="carla@ledgerbridge.local",
                full_name="Carla Finance",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            AppUserModel(
                id=SEED_IVAN_ID,
                auth_subject=SEED_IVAN_SUBJECT,
                email="ivan@ledgerbridge.local",
                full_name="Ivan Inactive",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            BusinessModel(
                id=SEED_PRIMARY_BUSINESS_ID,
                legal_name="Narra Kitchen Group Inc.",
                trade_name="Narra Kitchen Group",
                timezone="Asia/Manila",
                currency_code="PHP",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            BusinessModel(
                id=SEED_SECONDARY_BUSINESS_ID,
                legal_name="Sampaguita Dining Co.",
                trade_name="Sampaguita Dining",
                timezone="Asia/Manila",
                currency_code="PHP",
                status="active",
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
        ]
    )
    session.flush()
    session.add_all(
        [
            MembershipModel(
                id=UUID("10000000-0000-0000-0000-000000000001"),
                business_id=SEED_PRIMARY_BUSINESS_ID,
                user_id=SEED_ALICE_ID,
                role="tenant_admin",
                status="active",
                invited_at=SEEDED_AT,
                accepted_at=SEEDED_AT,
                created_by=SEED_ALICE_ID,
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            MembershipModel(
                id=UUID("10000000-0000-0000-0000-000000000002"),
                business_id=SEED_SECONDARY_BUSINESS_ID,
                user_id=SEED_ALICE_ID,
                role="viewer",
                status="active",
                invited_at=SEEDED_AT,
                accepted_at=SEEDED_AT,
                created_by=SEED_ALICE_ID,
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            MembershipModel(
                id=UUID("10000000-0000-0000-0000-000000000003"),
                business_id=SEED_PRIMARY_BUSINESS_ID,
                user_id=SEED_BOB_ID,
                role="viewer",
                status="active",
                invited_at=SEEDED_AT,
                accepted_at=SEEDED_AT,
                created_by=SEED_ALICE_ID,
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            MembershipModel(
                id=UUID("10000000-0000-0000-0000-000000000004"),
                business_id=SEED_PRIMARY_BUSINESS_ID,
                user_id=SEED_CARLA_ID,
                role="finance_manager",
                status="active",
                invited_at=SEEDED_AT,
                accepted_at=SEEDED_AT,
                created_by=SEED_ALICE_ID,
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
            MembershipModel(
                id=UUID("10000000-0000-0000-0000-000000000005"),
                business_id=SEED_PRIMARY_BUSINESS_ID,
                user_id=SEED_IVAN_ID,
                role="bookkeeper",
                status="inactive",
                invited_at=SEEDED_AT,
                accepted_at=None,
                created_by=SEED_ALICE_ID,
                created_at=SEEDED_AT,
                updated_at=SEEDED_AT,
            ),
        ]
    )
    session.commit()
