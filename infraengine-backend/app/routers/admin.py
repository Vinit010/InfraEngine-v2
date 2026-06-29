"""
Admin-only endpoints:
  GET   /admin/experts/pending          -> list experts awaiting approval
  PATCH /admin/experts/{id}/approve      -> approve an expert
  PATCH /admin/experts/{id}/reject       -> reject an expert
  POST  /admin/queries/{id}/assign       -> assign an expert's proposal to a query
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import require_role
from app.models.proposal import Proposal
from app.models.query import Query, QueryStatus
from app.models.user import User, UserRole, ExpertStatus
from app.schemas.proposal import AssignRequest
from app.schemas.query import QueryPublic
from app.schemas.user import UserPublic
from app.routers.queries import _to_public

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/experts/pending", response_model=list[UserPublic])
def list_pending_experts(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    experts = (
        db.query(User)
        .filter(User.role == UserRole.EXPERT, User.expert_status == ExpertStatus.PENDING)
        .all()
    )
    return [UserPublic.from_orm_user(e) for e in experts]


@router.patch("/experts/{expert_id}/approve", response_model=UserPublic)
def approve_expert(
    expert_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    expert = db.query(User).filter(User.id == expert_id, User.role == UserRole.EXPERT).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found.")
    expert.expert_status = ExpertStatus.APPROVED
    db.commit()
    db.refresh(expert)
    return UserPublic.from_orm_user(expert)


@router.patch("/experts/{expert_id}/reject", response_model=UserPublic)
def reject_expert(
    expert_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    expert = db.query(User).filter(User.id == expert_id, User.role == UserRole.EXPERT).first()
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found.")
    expert.expert_status = ExpertStatus.REJECTED
    db.commit()
    db.refresh(expert)
    return UserPublic.from_orm_user(expert)


@router.post("/queries/{query_id}/assign", response_model=QueryPublic)
def assign_expert_to_query(
    query_id: str,
    payload: AssignRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found.")

    proposal = (
        db.query(Proposal)
        .filter(Proposal.query_id == query_id, Proposal.expert_id == payload.expert_id)
        .first()
    )
    if not proposal:
        raise HTTPException(status_code=400, detail="That expert has not submitted a proposal for this query.")

    query.assigned_expert_id = payload.expert_id
    query.status = QueryStatus.ASSIGNED
    db.commit()
    db.refresh(query)

    return _to_public(query)
