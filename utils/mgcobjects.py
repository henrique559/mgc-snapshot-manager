from pydantic import BaseModel, ValidationError, Field
from typing import List, Optional
from enum import Enum

class HttpMethod(str, Enum):
    PUT = "PUT"
    GET = "GET"
    DELETE = "DELETE"
    POST = "POST"
    PATCH = "PATCH"

class MagaluRequestPayload(BaseModel):
    method: Optional[HttpMethod] = HttpMethod.GET
    region: Optional[str] = 'br-se1'
    product: Optional[str] = 'compute'
    category: Optional[str] = 'instances'
    id: Optional[str] = ''
    data: Optional[dict] = {}
