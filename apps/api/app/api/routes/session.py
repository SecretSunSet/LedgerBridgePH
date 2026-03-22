from typing import Annotated

from fastapi import APIRouter, Depends, Request

from app.api.http import build_meta, get_request_id
from app.domain.identity import AuthenticatedActor
from app.repositories.identity import IdentityRepository, get_identity_repository
from app.schemas.identity import (
    MembershipListEnvelope,
    MembershipResponse,
    UserEnvelope,
    UserResponse,
)
from app.services.auth import get_current_actor

router = APIRouter(prefix="/v1", tags=["Session"])

CurrentActorDependency = Annotated[AuthenticatedActor, Depends(get_current_actor)]
IdentityRepositoryDependency = Annotated[
    IdentityRepository, Depends(get_identity_repository)
]


@router.get("/me", response_model=UserEnvelope)
async def get_me(
    request: Request,
    actor: CurrentActorDependency,
) -> UserEnvelope:
    return UserEnvelope(
        data=UserResponse.from_record(actor.user),
        meta=build_meta(get_request_id(request)),
    )


@router.get("/me/memberships", response_model=MembershipListEnvelope)
async def list_my_memberships(
    request: Request,
    actor: CurrentActorDependency,
    repository: IdentityRepositoryDependency,
) -> MembershipListEnvelope:
    memberships = repository.list_memberships_for_user(actor.user.id)
    return MembershipListEnvelope(
        data=[
            MembershipResponse.from_view(membership, include_business=True)
            for membership in memberships
        ],
        meta=build_meta(get_request_id(request)),
    )
