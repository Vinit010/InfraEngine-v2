"""initial schema

Revision ID: 0001_initial
Revises:
Create Date: 2026-06-27

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    user_role = sa.Enum("client", "expert", "admin", name="userrole")
    expert_status = sa.Enum("pending", "approved", "rejected", name="expertstatus")
    query_category = sa.Enum(
        "cloud_cost", "code_perf", "cicd", "database", "architecture", name="querycategory"
    )
    query_status = sa.Enum(
        "open", "reviewing", "assigned", "in_progress", "completed", name="querystatus"
    )

    op.create_table(
        "users",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("email", sa.String(), nullable=False, unique=True),
        sa.Column("hashed_password", sa.String(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("role", user_role, nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("company_name", sa.String(), nullable=True),
        sa.Column("title", sa.String(), nullable=True),
        sa.Column("bio", sa.Text(), nullable=True),
        sa.Column("skills", sa.String(), nullable=True),
        sa.Column("categories", sa.String(), nullable=True),
        sa.Column("years_experience", sa.Integer(), nullable=True),
        sa.Column("portfolio_url", sa.String(), nullable=True),
        sa.Column("expert_status", expert_status, nullable=True),
        sa.Column("rating", sa.Float(), nullable=True),
        sa.Column("completed_projects", sa.Integer(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=True),
    )
    op.create_index("ix_users_email", "users", ["email"])

    op.create_table(
        "queries",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("category", query_category, nullable=False),
        sa.Column("budget", sa.String(), nullable=True),
        sa.Column("timeline", sa.String(), nullable=True),
        sa.Column("status", query_status, nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("client_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("assigned_expert_id", sa.String(), sa.ForeignKey("users.id"), nullable=True),
    )

    op.create_table(
        "proposals",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("proposed_rate", sa.String(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("query_id", sa.String(), sa.ForeignKey("queries.id"), nullable=False),
        sa.Column("expert_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.UniqueConstraint("query_id", "expert_id", name="uq_proposal_query_expert"),
    )


def downgrade() -> None:
    op.drop_table("proposals")
    op.drop_table("queries")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
