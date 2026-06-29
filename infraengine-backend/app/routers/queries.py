"""
Query endpoints:
  POST /queries              -> client posts a new query
  GET  /queries               -> list all queries (filterable by category/status)
  GET  /queries/{id}           -> get one query with proposal count
  PATCH /queries/{id}/status   -> admin updates status manually (rarely needed directly)
"""

from fastapi import APIRouter, Depends, HTTPException, Query as QueryParam
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user, require_role
from app.models.query import Query, QueryCategory, QueryStatus
from app.models.user import User, UserRole
from app.schemas.query import QueryCreate, QueryPublic, QueryUpdateStatus

router = APIRouter(prefix="/queries", tags=["queries"])


def _to_public(q: Query) -> QueryPublic:
    return QueryPublic(
        id=q.id,
        title=q.title,
        description=q.description,
        category=q.category,
        budget=q.budget,
        timeline=q.timeline,
        status=q.status,
        created_at=q.created_at,
        client_id=q.client_id,
        client_name=q.client.name if q.client else None,
        assigned_expert_id=q.assigned_expert_id,
        proposal_count=len(q.proposals),
    )


@router.post("", response_model=QueryPublic, status_code=201)
def create_query(
    payload: QueryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.CLIENT)),
):
    query = Query(
        title=payload.title,
        description=payload.description,
        category=payload.category,
        budget=payload.budget,
        timeline=payload.timeline,
        client_id=current_user.id,
        status=QueryStatus.OPEN,
    )
    db.add(query)
    db.commit()
    db.refresh(query)
    return _to_public(query)


@router.get("", response_model=list[QueryPublic])
def list_queries(
    category: QueryCategory | None = QueryParam(default=None),
    status_filter: QueryStatus | None = QueryParam(default=None, alias="status"),
    db: Session = Depends(get_db),
):
    q = db.query(Query)
    if category:
        q = q.filter(Query.category == category)
    if status_filter:
        q = q.filter(Query.status == status_filter)
    queries = q.order_by(Query.created_at.desc()).all()
    return [_to_public(q) for q in queries]


@router.get("/{query_id}", response_model=QueryPublic)
def get_query(query_id: str, db: Session = Depends(get_db)):
    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found.")
    return _to_public(query)


@router.patch("/{query_id}/status", response_model=QueryPublic)
def update_query_status(
    query_id: str,
    payload: QueryUpdateStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(UserRole.ADMIN)),
):
    query = db.query(Query).filter(Query.id == query_id).first()
    if not query:
        raise HTTPException(status_code=404, detail="Query not found.")
    query.status = payload.status
    db.commit()
    db.refresh(query)
    return _to_public(query)
