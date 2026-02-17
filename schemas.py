from pydantic import BaseModel
from typing import List, Optional, Generic, TypeVar

T = TypeVar("T")

class Pagination(BaseModel):
    total_pages: int
    total_elements: int
    current_page: int
    current_elements: int

class Header(BaseModel, Generic[T]):
    transaction_time: str
    result_code: str
    description: str
    data: Optional[T] = None
    pagination: Optional[Pagination] = None

    @classmethod
    def ok(cls, data: T = None, pagination: Pagination = None):
        import datetime
        return cls(
            transaction_time=datetime.datetime.now().isoformat(),
            result_code="OK",
            description="OK",
            data=data,
            pagination=pagination
        )

    @classmethod
    def error(cls, description: str):
        import datetime
        return cls(
            transaction_time=datetime.datetime.now().isoformat(),
            result_code="ERROR",
            description=description
        )

class ContentResponse(BaseModel):
    id: int
    number: Optional[str]
    title: Optional[str]
    write_date: Optional[str]
    writer: Optional[str]
    count: Optional[str]
    recommend: Optional[str]
    reply_count: Optional[str]
    content: Optional[str]
    picture: Optional[str]

    class Config:
        from_attributes = True

class ReplyResponse(BaseModel):
    id: int
    write_date: Optional[str]
    writer: Optional[str]
    content: Optional[str]
    is_re_reply: Optional[str]
    index_in_content: Optional[str]
    content_id: Optional[int]

    class Config:
        from_attributes = True
