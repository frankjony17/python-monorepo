from pydantic import BaseModel, Field


class AccessControlAllowOrigin(BaseModel):
  access_control_allow_origin: str = Field(
    min_length=1,
    max_length=255,
    description="The value of the `Access-Control-Allow-Origin` response header indicates whether the response can be shared with requesting code from the given origin.",
    examples=["*"],
  )
