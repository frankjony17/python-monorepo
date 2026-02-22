from common_schemas.schemas.common.access_control_allow_origin import AccessControlAllowOrigin
from common_schemas.schemas.common.correlation_id import CorrelationId
from common_schemas.schemas.common.idempotency_key import IdempotencyKey
from common_schemas.schemas.common.rate_limit_headers import RateLimitHeaders


class HeadersResponse(IdempotencyKey, CorrelationId, AccessControlAllowOrigin, RateLimitHeaders):
  pass
