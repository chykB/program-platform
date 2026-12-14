"""Establish the Alembic revision baseline before adding domain tables."""

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Record the baseline revision."""


def downgrade() -> None:
    """Remove the baseline revision marker."""
