"""add user_stories to projects table

Revision ID: 005
Revises: 004
Create Date: 2026-07-24

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "005"
down_revision: Union[str, None] = "004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("projects", sa.Column("user_stories", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("projects", "user_stories")
