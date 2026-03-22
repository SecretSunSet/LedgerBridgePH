from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Request, status

from app.api.http import build_meta, get_request_id
from app.core.errors import ApiError
from app.domain.identity import AuthenticatedActor
from app.repositories.identity import IdentityRepository, get_identity_repository
from app.schemas.identity import (
    CreateMembershipRequest,
    MembershipEnvelope,
    MembershipListEnvelope,
    MembershipResponse,
)
from app.services.auth import get_current_actor
from app.services.authorization import (
    READ_MEMBERSHIP_ROLES,
    WRITE_MEMBERSHIP_ROLES,
    AuthorizationService,
    get_authorization_service,
)

router = APIRouter(prefix="/v1/businesses/{business_id}", tags=["Businesses"])

CurrentActorDependency = Annotated[AuthenticatedActor, Depends(get_current_actor)]
AuthorizationServiceDependency = Annotated[
    AuthorizationService, Depends(get_authorization_service)
]
IdentityRepositoryDependency = Annotated[
    IdentityRepository, Depends(get_identity_repository)
]


@router.get("/memberships", response_model=MembershipListEnvelope)
async def list_business_memberships(
    request: Request,
    business_id: UUID,
    actor: CurrentActorDependency,
    authorization_service: AuthorizationServiceDependency,
    repository: IdentityRepositoryDependency,
) -> MembershipListEnvelope:
    authorization_service.require_business_access(
        actor=actor,
        business_id=business_id,
        allowed_roles=READ_MEMBERSHIP_ROLES,
    )
    memberships = repository.list_memberships_for_business(business_id)
    return MembershipListEnvelope(
        data=[
            MembershipResponse.from_view(membership, include_user=True)
            for membership in memberships
        ],
        meta=build_meta(get_request_id(request)),
    )


@router.post(
    "/memberships",
    response_model=MembershipEnvelope,
    status_code=status.HTTP_201_CREATED,
)
async def create_membership(
    request: Request,
    business_id: UUID,
    payload: CreateMembershipRequest,
    actor: CurrentActorDependency,
    authorization_service: AuthorizationServiceDependency,
    repository: IdentityRepositoryDependency,
) -> MembershipEnvelope:
    business_access = authorization_service.require_business_access(
        actor=actor,
        business_id=business_id,
        allowed_roles=WRITE_MEMBERSHIP_ROLES,
    )

    try:
        membership = repository.create_membership(
            business_id=business_id,
            auth_subject=payload.auth_subject,
            email=payload.email,
            full_name=payload.full_name,
            role=payload.role,
            created_by_user_id=business_access.actor.user.id,
            actor_role=business_access.membership.role,
            correlation_id=get_request_id(request),
        )
    except KeyError as exc:
        raise ApiError(
            404,
            "BUSINESS_NOT_FOUND",
            "Business was not found or is not visible to the current actor.",
        ) from exc
    except ValueError as exc:
        raise ApiError(
            409,
            "MEMBERSHIP_ALREADY_EXISTS",
            "A membership for that subject already exists in the selected business.",
        ) from exc

    return MembershipEnvelope(
        data=MembershipResponse.from_view(membership, include_user=True),
        meta=build_meta(get_request_id(request)),
    )
