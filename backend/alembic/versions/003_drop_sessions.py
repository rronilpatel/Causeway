"""drop sessions

Revision ID: 003
Revises: 002
Create Date: 2026-07-21

"""
from typing import Sequence, Union

from alembic import op

revision: str = "003"
down_revision: Union[str, None] = "002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_table("sessions")


def downgrade() -> None:
    raise NotImplementedError("Cannot recreate sessions table")
