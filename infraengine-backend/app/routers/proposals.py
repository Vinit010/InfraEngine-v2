"""
Proposal endpoints:
  POST /queries/{query_id}/proposals   -> expert submits a proposal
  GET  /queries/{query_id}/proposals   -> list proposals for a query
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import require_role
from app.models.proposal import Proposal
from app.models.query import Query, QueryStatus
from app.models.user import User, UserRole, ExpertStatus
from app.schemas.proposal import ProposalCreate, ProposalPublic

router = APIRouter(prefix="/queries/{query_id}/proposals", tags=["proposals"])


def _to_public(p: Proposal) -> ProposalPublic:
    return ProposalPublic(
        id=p.id,
        message=p.message,
        proposed_rate=p.proposed_rate,
        created_at=p.created_at,
        query_id=p.query_id,
        expert_id=p.expert_id,
        expert_name=p.expert.name if p.expert else None,
        expert_title=p.expert.title if p.expert else None,
    )


@router.post("", response_model=ProposalPublic, status_code=201)
def submit_proposal(
    query_id: str,
    payload: ProposalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.EXPERT)),
):
    if current_user.expert_status != ExpertStatus.APPROVED:
        raise HTTPException(
            status_code=403,
            detail="Your expert application must be approved before you can submit proposals.",
        )

    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found.")
    if query.status not in (QueryStatus.OPEN, QueryStatus.REVIEWING):
        raise HTTPException(status_code=400, detail="This query is no longer accepting proposals.")

    proposal = Proposal(
        message=payload.message,
        proposed_rate=payload.proposed_rate,
        query_id=query_id,
        expert_id=current_user.id,
    )
    db.add(proposal)

    # Move query into "reviewing" once it has at least one proposal
    if query.status == QueryStatus.OPEN:
        query.status = QueryStatus.REVIEWING

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="You've already submitted a proposal for this query.")

    db.refresh(proposal)
    return _to_public(proposal)


@router.get("", response_model=list[ProposalPublic])
def list_proposals(query_id: str, db: Session = Depends(get_db)):
    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found.")
    return [_to_public(p) for p in query.proposals]
