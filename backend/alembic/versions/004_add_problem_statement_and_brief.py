"""add problem_statement and project_brief

Revision ID: 004
Revises: 003
Create Date: 2026-07-24

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "004"
down_revision: Union[str, None] = "003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("projects", sa.Column("problem_statement", sa.Text(), nullable=True))
    op.add_column("projects", sa.Column("project_brief", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("projects", "project_brief")
    op.drop_column("projects", "problem_statement")
