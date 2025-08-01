# schemas.py
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List

# === Book Schemas ===
class BookBase(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    isbn: str = Field(..., min_length=10, max_length=13)
    copies: int = Field(default=1, ge=0)
    low_stock_threshold: int = Field(default=1, ge=0)

class BookCreate(BookBase):
    pass

class Book(BookBase):
    book_id: int

    class Config:
        from_attributes = True


# === Member Schemas ===
class MemberBase(BaseModel):
    name: str = Field(..., min_length=1)
    email: str = Field(..., pattern=r"[^@]+@[^@]+\.[^@]+")
    phone: Optional[str] = None

class MemberCreate(MemberBase):
    pass

class Member(MemberBase):
    member_id: int

    class Config:
        from_attributes = True


# === Issue Book Schema ===
class IssueBook(BaseModel):
    book_id: int
    member_id: int


# === Issued Book Response (for /issued/) ===
class IssuedBookResponse(BaseModel):
    issue_id: int
    book_id: int
    member_id: int
    issue_date: datetime

    class Config:
        from_attributes = True


# === Issue Response (for /issue/) ===
class IssueResponse(BaseModel):
    issue_id: int
    book_id: int
    member_id: int
    issue_date: datetime

    class Config:
        from_attributes = True


# === Alert Schemas ===
class AlertBase(BaseModel):
    message: str
    book_id: Optional[int] = None

class AlertCreate(AlertBase):
    pass

class Alert(AlertBase):
    alert_id: int
    created_at: datetime

    class Config:
        from_attributes = True