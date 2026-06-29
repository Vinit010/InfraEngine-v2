"""
Query model: a client's optimization request (cloud cost, code performance, etc).
"""

import enum
import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Enum as SAEnum, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class QueryCategory(str, enum.Enum):
    CLOUD_COST = "cloud_cost"
    CODE_PERF = "code_perf"
    CICD = "cicd"
    DATABASE = "database"
    ARCHITECTURE = "architecture"


class QueryStatus(str, enum.Enum):
    OPEN = "open"
    REVIEWING = "reviewing"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


def generate_uuid() -> str:
    return str(uuid.uuid4())


class Query(Base):
    __tablename__ = "queries"

    id = Column(String, primary_key=True, default=generate_uuid)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    category = Column(SAEnum(QueryCategory), nullable=False)
    budget = Column(String, nullable=True)
    timeline = Column(String, nullable=True)
    status = Column(SAEnum(QueryStatus), nullable=False, default=QueryStatus.OPEN)
    created_at = Column(DateTime, default=datetime.utcnow)

    client_id = Column(String, ForeignKey("users.id"), nullable=False)
    assigned_expert_id = Column(String, ForeignKey("users.id"), nullable=True)

    client = relationship("User", back_populates="queries", foreign_keys=[client_id])
    assigned_expert = relationship("User", foreign_keys=[assigned_expert_id])
    proposals = relationship("Proposal", back_populates="query", cascade="all, delete-orphan")
