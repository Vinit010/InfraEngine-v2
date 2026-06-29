"""
Public expert browsing:
  GET /experts            -> list approved experts (filterable by category)
  GET /experts/{id}        -> get one expert's public profile
"""

from fastapi import APIRouter, Depends, HTTPException, Query as QueryParam
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.query import QueryCategory
from app.models.user import User, UserRole, ExpertStatus
from app.schemas.user import UserPublic

router = APIRouter(prefix="/experts", tags=["experts"])


@router.get("", response_model=list[UserPublic])
def list_experts(
    category: QueryCategory | None = QueryParam(default=None),
    db: Session = Depends(get_db),
):
    q = db.query(User).filter(User.role == UserRole.EXPERT, User.expert_status == ExpertStatus.APPROVED)
    experts = q.all()
    if category:
        experts = [e for e in experts if e.categories and category.value in e.categories.split(",")]
    return [UserPublic.from_orm_user(e) for e in experts]


@router.get("/{expert_id}", response_model=UserPublic)
def get_expert(expert_id: str, db: Session = Depends(get_db)):
    expert = (
        db.query(User)
        .filter(User.id == expert_id, User.role == UserRole.EXPERT, User.expert_status == ExpertStatus.APPROVED)
        .first()
    )
    if not expert:
        raise HTTPException(status_code=404, detail="Expert not found.")
    return UserPublic.from_orm_user(expert)
