# models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Book(Base):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    isbn = Column(String, unique=True, nullable=False)
    copies = Column(Integer, default=1)
    low_stock_threshold = Column(Integer, default=1)

    issued_books = relationship("IssuedBook", back_populates="book")
    alerts = relationship("Alert", back_populates="book")


class Member(Base):
    __tablename__ = "members"

    member_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)

    issued_books = relationship("IssuedBook", back_populates="member")


class IssuedBook(Base):
    __tablename__ = "issued_books"

    issue_id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.book_id"))
    member_id = Column(Integer, ForeignKey("members.member_id"))
    issue_date = Column(DateTime, default=datetime.utcnow)

    book = relationship("Book", back_populates="issued_books")
    member = relationship("Member", back_populates="issued_books")


class Alert(Base):
    __tablename__ = "alerts"

    alert_id = Column(Integer, primary_key=True, index=True)
    message = Column(Text, nullable=False)
    book_id = Column(Integer, ForeignKey("books.book_id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    book = relationship("Book", back_populates="alerts")