from common_schemas.base_enum import BaseEnum


class UsageProofStatus(BaseEnum):
  pending = "pending"
  under_review = "under_review"
  approved = "approved"
  rejected = "rejected"
