# crud.py
from sqlalchemy.orm import Session
from models import Book, Member, IssuedBook

def get_all_books(db: Session):
    return db.query(Book).all()

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.book_id == book_id).first()

def get_book_by_isbn(db: Session, isbn: str):
    return db.query(Book).filter(Book.isbn == isbn).first()

def create_book(db: Session, book):
    db_book = Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, book_data):
    db_book = get_book(db, book_id)
    if not db_book:
        return None
    for key, value in book_data.dict(exclude_unset=True).items():
        setattr(db_book, key, value)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = get_book(db, book_id)
    if not db_book:
        return False
    db.delete(db_book)
    db.commit()
    return True


def get_all_members(db: Session):
    return db.query(Member).all()

def get_member(db: Session, member_id: int):
    return db.query(Member).filter(Member.member_id == member_id).first()

def get_member_by_email(db: Session, email: str):
    return db.query(Member).filter(Member.email == email).first()

def create_member(db: Session, member):
    db_member = Member(**member.dict())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member

def update_member(db: Session, member_id: int, member_data):
    db_member = get_member(db, member_id)
    if not db_member:
        return None
    for key, value in member_data.dict(exclude_unset=True).items():
        setattr(db_member, key, value)
    db.commit()
    db.refresh(db_member)
    return db_member

def delete_member(db: Session, member_id: int):
    db_member = get_member(db, member_id)
    if not db_member:
        return False
    db.delete(db_member)
    db.commit()
    return True


def issue_book(db: Session, issue_data):
    book = db.query(Book).filter(Book.book_id == issue_data.book_id).first()
    member = db.query(Member).filter(Member.member_id == issue_data.member_id).first()

    if not book or not member:
        return {"error": "Invalid book or member ID"}

    if book.copies <= 0:
        return {"error": "No copies available"}

    existing = db.query(IssuedBook).filter(
        IssuedBook.book_id == issue_data.book_id,
        IssuedBook.member_id == issue_data.member_id
    ).first()
    if existing:
        return {"error": "Book already issued to this member"}

    issued = IssuedBook(book_id=issue_data.book_id, member_id=issue_data.member_id)
    db.add(issued)
    book.copies -= 1

    LOW_STOCK_THRESHOLD = book.low_stock_threshold
    if book.copies <= LOW_STOCK_THRESHOLD:
        from utils import trigger_low_stock_alert
        trigger_low_stock_alert(db, book.book_id, book.title, book.author, book.copies, LOW_STOCK_THRESHOLD)

    db.commit()
    db.refresh(issued)
    return issued


def return_book(db: Session, book_id: int, member_id: int):
    issued = db.query(IssuedBook).filter(
        IssuedBook.book_id == book_id,
        IssuedBook.member_id == member_id
    ).first()

    if not issued:
        return {"error": "This book was not issued to the member"}

    book = db.query(Book).filter(Book.book_id == book_id).first()
    book.copies += 1

    db.delete(issued)
    db.commit()
    return {"message": "Book returned successfully"}


def get_issued_books(db: Session):
    return db.query(IssuedBook).all()