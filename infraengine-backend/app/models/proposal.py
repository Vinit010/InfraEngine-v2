"""
Proposal model: an expert's application to work on a specific query.
"""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Text, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base


def generate_uuid() -> str:
    return str(uuid.uuid4())


class Proposal(Base):
    __tablename__ = "proposals"
    __table_args__ = (
        # An expert can only submit one proposal per query
        UniqueConstraint("query_id", "expert_id", name="uq_proposal_query_expert"),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    message = Column(Text, nullable=False)
    proposed_rate = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    query_id = Column(String, ForeignKey("queries.id"), nullable=False)
    expert_id = Column(String, ForeignKey("users.id"), nullable=False)

    query = relationship("Query", back_populates="proposals")
    expert = relationship("User", back_populates="proposals", foreign_keys=[expert_id])
