"""create keyword tables

Revision ID: 001
Revises:
Create Date: 2025-01-01 00:00:00.000000
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "keyword_discovery_jobs",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("project_id", sa.Integer(), nullable=False),
        sa.Column("seed_keywords", sa.JSON(), nullable=False),
        sa.Column("language", sa.String(10), nullable=False, server_default="ja"),
        sa.Column("country", sa.String(10), nullable=False, server_default="JP"),
        sa.Column("max_keywords", sa.Integer(), nullable=False, server_default="100"),
        sa.Column(
            "status",
            sa.Enum("pending", "running", "completed", "failed", name="jobstatus"),
            nullable=False,
            server_default="pending",
        ),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("result_summary", sa.JSON(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_keyword_discovery_jobs_id", "keyword_discovery_jobs", ["id"])
    op.create_index("ix_keyword_discovery_jobs_project_id", "keyword_discovery_jobs", ["project_id"])

    op.create_table(
        "keywords",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("keyword", sa.String(500), nullable=False),
        sa.Column("search_volume", sa.Integer(), nullable=True),
        sa.Column("cpc", sa.Float(), nullable=True),
        sa.Column("competition", sa.Float(), nullable=True),
        sa.Column("difficulty", sa.Float(), nullable=True),
        sa.Column("relevance_score", sa.Float(), nullable=True),
        sa.Column(
            "intent",
            sa.Enum(
                "informational",
                "navigational",
                "transactional",
                "commercial",
                "unknown",
                name="keywordintent",
            ),
            nullable=False,
            server_default="unknown",
        ),
        sa.Column("source", sa.String(100), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column(
            "status",
            sa.Enum("active", "archived", "pending", name="keywordstatus"),
            nullable=False,
            server_default="active",
        ),
        sa.Column("project_id", sa.Integer(), nullable=False),
        sa.Column("discovery_job_id", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["discovery_job_id"], ["keyword_discovery_jobs.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_keywords_id", "keywords", ["id"])
    op.create_index("ix_keywords_keyword", "keywords", ["keyword"])
    op.create_index("ix_keywords_project_id", "keywords", ["project_id"])

    op.create_table(
        "keyword_groups",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("project_id", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_keyword_groups_id", "keyword_groups", ["id"])
    op.create_index("ix_keyword_groups_project_id", "keyword_groups", ["project_id"])

    op.create_table(
        "keyword_group_items",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("keyword_group_id", sa.Integer(), nullable=False),
        sa.Column("keyword_id", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["keyword_group_id"], ["keyword_groups.id"]),
        sa.ForeignKeyConstraint(["keyword_id"], ["keywords.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_keyword_group_items_id", "keyword_group_items", ["id"])


def downgrade() -> None:
    op.drop_table("keyword_group_items")
    op.drop_table("keyword_groups")
    op.drop_table("keywords")
    op.drop_table("keyword_discovery_jobs")
    op.execute("DROP TYPE IF EXISTS jobstatus")
    op.execute("DROP TYPE IF EXISTS keywordintent")
    op.execute("DROP TYPE IF EXISTS keywordstatus")
