"""add user status

Revision ID: dbe1f5d7bb5a
Revises: b3db3cf06450
Create Date: 2026-12-23 11:29:15.580370

"""

from typing import Sequence, Union

from alembic import op
from sqlalchemy import Column, BOOLEAN, true, false

# revision identifiers, used by Alembic.
revision: str = "dbe1f5d7bb5a"
down_revision: Union[str, Sequence[str], None] = "b3db3cf06450"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """
    Add extra info to users
    - active (bool): To prevent us from getting user info if they aren't active
    - superuser (bool): To allow for extra info retrieval if they're an admin
    """

    op.add_column(
        "users",
        Column(
            "active",
            BOOLEAN,
            server_default=true(),
            nullable=False,
        ),
    )

    op.add_column(
        "users",
        Column(
            "superuser",
            BOOLEAN,
            server_default=false(),
            nullable=False,
        ),
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("users", "active")
    op.drop_column("users", "superuser")
    pass
