"""drop state_history

Revision ID: 002
Revises: 001
Create Date: 2026-07-21

"""
from typing import Sequence, Union

from alembic import op

revision: str = "002"
down_revision: Union[str, None] = "001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("DROP TABLE IF EXISTS state_history CASCADE;")


def downgrade() -> None:
    raise NotImplementedError("Cannot recreate state_history table")
