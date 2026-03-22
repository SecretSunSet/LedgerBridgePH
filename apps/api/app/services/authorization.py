from collections.abc import Collection
from typing import Annotated
from uuid import UUID

from fastapi import Depends

from app.core.errors import ApiError
from app.domain.identity import (
    AuthenticatedActor,
    BusinessAccess,
    MembershipRole,
    RecordStatus,
)
from app.repositories.identity import IdentityRepository, get_identity_repository

READ_MEMBERSHIP_ROLES = frozenset(
    {
        MembershipRole.TENANT_ADMIN,
        MembershipRole.FINANCE_MANAGER,
    }
)
WRITE_MEMBERSHIP_ROLES = frozenset({MembershipRole.TENANT_ADMIN})


IdentityRepositoryDependency = Annotated[
    IdentityRepository, Depends(get_identity_repository)
]


class AuthorizationService:
    def __init__(self, repository: IdentityRepository) -> None:
        self.repository = repository

    def require_business_access(
        self,
        *,
        actor: AuthenticatedActor,
        business_id: UUID,
        allowed_roles: Collection[MembershipRole] | None = None,
    ) -> BusinessAccess:
        membership_view = self.repository.get_membership_for_user(
            user_id=actor.user.id,
            business_id=business_id,
        )

        if (
            membership_view is None
            or membership_view.membership.status != RecordStatus.ACTIVE
        ):
            raise ApiError(
                404,
                "BUSINESS_NOT_FOUND",
                "Business was not found or is not visible to the current actor.",
            )

        if allowed_roles is not None and membership_view.membership.role not in set(
            allowed_roles
        ):
            raise ApiError(
                403,
                "FORBIDDEN",
                "The current membership role cannot perform this action.",
            )

        return BusinessAccess(
            actor=actor,
            business=membership_view.business,
            membership=membership_view.membership,
        )


async def get_authorization_service(
    repository: IdentityRepositoryDependency,
) -> AuthorizationService:
    return AuthorizationService(repository=repository)
