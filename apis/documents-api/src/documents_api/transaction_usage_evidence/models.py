from __future__ import annotations

from uuid import UUID

from common_schemas.enums.documents.usage_proof_status import UsageProofStatus
from database.base.base_model import BaseOrmModel
from database.mixin.soft_delete_mixin_model import SoftDeleteMixin
from database.mixin.timestamp_mixin_model import TimestampMixin
from database.mixin.uuid_mixin_model import UuidMixin
from sqlalchemy import Enum
from sqlalchemy.orm import Mapped, mapped_column


class TransactionUsageEvidenceModel(BaseOrmModel, UuidMixin, TimestampMixin, SoftDeleteMixin):
  transaction_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
  account_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
  client_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
  tax_benefit_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
  benefit_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
  status: Mapped[UsageProofStatus] = mapped_column(
    Enum(
      UsageProofStatus,
      name="usage_proof_status",
      inherit_schema=True,
    ),
    nullable=False,
    server_default=UsageProofStatus.pending,
    index=True,
  )

  def model_dump(self) -> dict:
    return {
      "id": self.id,
      "transaction_id": self.transaction_id,
      "account_id": self.account_id,
      "client_id": self.client_id,
      "tax_benefit_id": self.tax_benefit_id,
      "benefit_id": self.benefit_id,
      "status": self.status,
      "created_at": self.created_at,
      "updated_at": self.updated_at,
      "deleted_at": self.deleted_at,
    }
