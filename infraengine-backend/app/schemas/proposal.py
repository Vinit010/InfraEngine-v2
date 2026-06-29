from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ProposalCreate(BaseModel):
    message: str
    proposed_rate: Optional[str] = None


class ProposalPublic(BaseModel):
    id: str
    message: str
    proposed_rate: Optional[str] = None
    created_at: datetime
    query_id: str
    expert_id: str
    expert_name: Optional[str] = None
    expert_title: Optional[str] = None

    model_config = {"from_attributes": True}


class AssignRequest(BaseModel):
    expert_id: str
