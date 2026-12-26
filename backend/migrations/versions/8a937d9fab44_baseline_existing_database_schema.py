"""Baseline schema for SignSpeak.

Revision ID: 8a937d9fab44
Revises:
"""

from alembic import op
import sqlalchemy as sa


revision = "8a937d9fab44"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "signs",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("concept", sa.String(length=150), nullable=False),
        sa.Column("malayalam_text", sa.String(length=255), nullable=False),
        sa.Column("english_gloss", sa.String(length=150), nullable=False),
        sa.Column("video_path", sa.Text(), nullable=True),
        sa.Column("category", sa.String(length=100), nullable=True),
        sa.Column("is_verified", sa.Boolean(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name="signs_pkey"),
    )

    op.create_index("ix_signs_concept", "signs", ["concept"])
    op.create_index("ix_signs_id", "signs", ["id"])


def downgrade() -> None:
    op.drop_index("ix_signs_id", table_name="signs")
    op.drop_index("ix_signs_concept", table_name="signs")
    op.drop_table("signs")
