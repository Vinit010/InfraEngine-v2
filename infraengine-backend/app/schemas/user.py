"""
Pydantic schemas for User — request bodies and response shapes.
These are separate from the SQLAlchemy model so we never accidentally
return a hashed_password to the client.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from app.models.user import UserRole, ExpertStatus


class ClientSignup(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    name: str
    company_name: Optional[str] = None


class ExpertSignup(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    name: str
    title: str
    bio: str
    skills: list[str] = []
    categories: list[str] = []
    years_experience: Optional[int] = None
    portfolio_url: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole
    user_id: str
    name: str


class UserPublic(BaseModel):
    id: str
    name: str
    role: UserRole
    company_name: Optional[str] = None
    title: Optional[str] = None
    bio: Optional[str] = None
    skills: Optional[list[str]] = None
    categories: Optional[list[str]] = None
    years_experience: Optional[int] = None
    portfolio_url: Optional[str] = None
    expert_status: Optional[ExpertStatus] = None
    rating: Optional[float] = None
    completed_projects: Optional[int] = None

    model_config = {"from_attributes": True}

    @classmethod
    def from_orm_user(cls, user) -> "UserPublic":
        data = {
            "id": user.id,
            "name": user.name,
            "role": user.role,
            "company_name": user.company_name,
            "title": user.title,
            "bio": user.bio,
            "skills": user.skills.split(",") if user.skills else [],
            "categories": user.categories.split(",") if user.categories else [],
            "years_experience": user.years_experience,
            "portfolio_url": user.portfolio_url,
            "expert_status": user.expert_status,
            "rating": user.rating,
            "completed_projects": user.completed_projects,
        }
        return cls(**data)
