"""add is favorite to content

Revision ID: 6903973b991e
Revises: 856b2d318267
Create Date: 2026-12-20 10:28:55.460213

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '6903973b991e'
down_revision: Union[str, Sequence[str], None] = '856b2d318267'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    """Add is_favorite column to content."""
    op.add_column(
        'content',
        sa.Column(
            'is_favorite',
            sa.Boolean(),
            server_default=sa.text('false'),
            nullable=False
        )
    )


def downgrade() -> None:
    """Remove is_favorite column from content."""
    op.drop_column('content', 'is_favorite')

