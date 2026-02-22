"""create transaction_usage_evidence table

Revision ID: 001
Revises:
Create Date: 2025-12-23 13:30:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
  # Create the usage_proof_status enum if it doesn't exist
  op.execute(
    """
        DO $$ BEGIN
            CREATE TYPE usage_proof_status AS ENUM (
                'pending',
                'under_review',
                'approved',
                'rejected'
            );
        EXCEPTION
            WHEN duplicate_object THEN null;
        END $$;
        """
  )

  # Create the transaction_usage_evidence table (without status column first)
  op.create_table(
    "transaction_usage_evidence",
    sa.Column("id", sa.UUID(), server_default=sa.text("gen_random_uuid()"), nullable=False),
    sa.Column("transaction_id", sa.UUID(), nullable=False),
    sa.Column("account_id", sa.UUID(), nullable=False),
    sa.Column("client_id", sa.UUID(), nullable=False),
    sa.Column("tax_benefit_id", sa.UUID(), nullable=False),
    sa.Column("benefit_id", sa.UUID(), nullable=False),
    sa.Column("created_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    sa.Column("updated_at", sa.TIMESTAMP(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    sa.Column("deleted_at", sa.TIMESTAMP(timezone=True), nullable=True),
    sa.PrimaryKeyConstraint("id", name=op.f("pk__usage_proof_request")),
  )

  # Add the status column with the enum type (create_type=False prevents SQLAlchemy from creating it)
  op.add_column(
    "transaction_usage_evidence",
    sa.Column(
      "status",
      sa.Enum(
        "pending",
        "under_review",
        "approved",
        "rejected",
        name="usage_proof_status",
        create_type=False,
      ),
      nullable=False,
      server_default="pending",
    ),
  )

  # Create indexes for common query patterns
  op.create_index(op.f("ix__usage_proof_request__id"), "transaction_usage_evidence", ["id"], unique=True)
  op.create_index(
    op.f("ix__usage_proof_request__transaction_id"), "transaction_usage_evidence", ["transaction_id"], unique=False
  )
  op.create_index(
    op.f("ix__usage_proof_request__account_id"), "transaction_usage_evidence", ["account_id"], unique=False
  )
  op.create_index(op.f("ix__usage_proof_request__client_id"), "transaction_usage_evidence", ["client_id"], unique=False)
  op.create_index(
    op.f("ix__usage_proof_request__tax_benefit_id"), "transaction_usage_evidence", ["tax_benefit_id"], unique=False
  )
  op.create_index(
    op.f("ix__usage_proof_request__benefit_id"), "transaction_usage_evidence", ["benefit_id"], unique=False
  )
  op.create_index(op.f("ix__usage_proof_request__status"), "transaction_usage_evidence", ["status"], unique=False)


def downgrade() -> None:
  # Drop indexes
  op.drop_index(op.f("ix__usage_proof_request__status"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__benefit_id"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__tax_benefit_id"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__client_id"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__account_id"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__transaction_id"), table_name="transaction_usage_evidence")
  op.drop_index(op.f("ix__usage_proof_request__id"), table_name="transaction_usage_evidence")

  # Drop table
  op.drop_table("transaction_usage_evidence")

  # Drop enum if it exists
  op.execute(
    """
        DO $$ BEGIN
            DROP TYPE usage_proof_status;
        EXCEPTION
            WHEN undefined_object THEN null;
        END $$;
        """
  )
