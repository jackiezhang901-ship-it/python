"""
Common schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, Generic, TypeVar, List


class MessageResponse(BaseModel):
    """Standard message response"""
    message: str
    success: bool = True


class PaginationParams(BaseModel):
    """Pagination parameters"""
    page: int = Field(1, ge=1)
    page_size: int = Field(10, ge=1, le=100)


class PaginatedResponse(BaseModel, Generic[TypeVar]):
    """Paginated response wrapper"""
    items: List[TypeVar]
    total: int
    page: int
    page_size: int
    total_pages: int


class IDResponse(BaseModel):
    """ID response"""
    id: int
