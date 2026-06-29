from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from app.models.query import QueryCategory, QueryStatus


class QueryCreate(BaseModel):
    title: str
    description: str
    category: QueryCategory
    budget: Optional[str] = None
    timeline: Optional[str] = None


class QueryUpdateStatus(BaseModel):
    status: QueryStatus


class QueryPublic(BaseModel):
    id: str
    title: str
    description: str
    category: QueryCategory
    budget: Optional[str] = None
    timeline: Optional[str] = None
    status: QueryStatus
    created_at: datetime
    client_id: str
    client_name: Optional[str] = None
    assigned_expert_id: Optional[str] = None
    proposal_count: int = 0

    model_config = {"from_attributes": True}
