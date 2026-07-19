from ninja import Schema
from pydantic import Field

from ...constants import Status


class StatusResponse(Schema):
    status: Status


class PaginationSchema(Schema):
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
