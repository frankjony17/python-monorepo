from uuid import UUID

from common_schemas.enums.documents.usage_proof_status import UsageProofStatus
from database.base.base_repository import BaseRepository
from sqlalchemy import and_, select

from documents_api.transaction_usage_evidence.models import TransactionUsageEvidenceModel


class TransactionUsageEvidenceRepository(BaseRepository[TransactionUsageEvidenceModel]):
  async def create(
    self,
    model: TransactionUsageEvidenceModel,
    commit: bool = True,
  ) -> TransactionUsageEvidenceModel:
    self.async_session.add(model)

    await self.async_session.flush()

    if commit:
      await self.async_session.commit()
      await self.async_session.refresh(model)

    return model

  async def list(
    self,
    status: UsageProofStatus | None = None,
    client_ids: list[UUID] | None = None,
    tax_benefit_ids: list[UUID] | None = None,
    benefit_ids: list[UUID] | None = None,
    transaction_ids: list[UUID] | None = None,
    account_ids: list[UUID] | None = None,
    limit: int = 20,
    skip: int = 0,
  ) -> list[TransactionUsageEvidenceModel]:
    stmt = select(TransactionUsageEvidenceModel)
    conditions = []

    if status is not None:
      conditions.append(TransactionUsageEvidenceModel.status == status)

    if client_ids and len(client_ids) > 0:
      conditions.append(TransactionUsageEvidenceModel.client_id.in_(client_ids))

    if tax_benefit_ids and len(tax_benefit_ids) > 0:
      conditions.append(TransactionUsageEvidenceModel.tax_benefit_id.in_(tax_benefit_ids))

    if benefit_ids and len(benefit_ids) > 0:
      conditions.append(TransactionUsageEvidenceModel.benefit_id.in_(benefit_ids))

    if transaction_ids and len(transaction_ids) > 0:
      conditions.append(TransactionUsageEvidenceModel.transaction_id.in_(transaction_ids))

    if account_ids and len(account_ids) > 0:
      conditions.append(TransactionUsageEvidenceModel.account_id.in_(account_ids))

    # Filter out soft-deleted records
    conditions.append(TransactionUsageEvidenceModel.deleted_at.is_(None))

    if conditions:
      stmt = stmt.where(and_(*conditions))

    stmt = stmt.offset(skip).limit(limit)

    result = await self.async_session.execute(stmt)
    return list(result.scalars().all())
