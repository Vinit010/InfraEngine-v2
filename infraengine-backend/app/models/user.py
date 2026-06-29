"""
User model. Clients, experts, and admins all live in one table, distinguished
by `role`. This keeps auth simple (one login flow for everyone) while letting
each route enforce who's allowed to do what.
"""

import enum
import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Enum as SAEnum, Float, Integer, Text, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class UserRole(str, enum.Enum):
    CLIENT = "client"
    EXPERT = "expert"
    ADMIN = "admin"


class ExpertStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


def generate_uuid() -> str:
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    role = Column(SAEnum(UserRole), nullable=False, default=UserRole.CLIENT)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Client-specific (nullable for non-clients)
    company_name = Column(String, nullable=True)

    # Expert-specific (nullable for non-experts)
    title = Column(String, nullable=True)
    bio = Column(Text, nullable=True)
    skills = Column(String, nullable=True)  # comma-separated; simple for now
    categories = Column(String, nullable=True)  # comma-separated category keys
    years_experience = Column(Integer, nullable=True)
    portfolio_url = Column(String, nullable=True)
    expert_status = Column(SAEnum(ExpertStatus), nullable=True)  # set when role == EXPERT
    rating = Column(Float, default=0.0)
    completed_projects = Column(Integer, default=0)

    is_active = Column(Boolean, default=True)

    queries = relationship("Query", back_populates="client", foreign_keys="Query.client_id")
    proposals = relationship("Proposal", back_populates="expert", foreign_keys="Proposal.expert_id")
