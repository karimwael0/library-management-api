# main.py
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List
import database, crud, schemas
from datetime import datetime

# Create tables
database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Library Management System API",
    description="A modern REST API for managing a library with alerting.",
    version="1.0.0"
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# === Book Endpoints ===
@app.post("/books/", response_model=schemas.Book, status_code=201)
def add_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    if crud.get_book_by_isbn(db, book.isbn):
        raise HTTPException(status_code=400, detail="ISBN already exists")
    return crud.create_book(db, book)

@app.get("/books/", response_model=List[schemas.Book])
def list_books(db: Session = Depends(get_db)):
    return crud.get_all_books(db)

@app.get("/books/{book_id}", response_model=schemas.Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=schemas.Book)
def edit_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    updated = crud.update_book(db, book_id, book)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return updated

@app.delete("/books/{book_id}", status_code=204)
def remove_book(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id):
        raise HTTPException(status_code=404, detail="Book not found")
    return


# === Member Endpoints ===
@app.post("/members/", response_model=schemas.Member, status_code=201)
def add_member(member: schemas.MemberCreate, db: Session = Depends(get_db)):
    if crud.get_member_by_email(db, member.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_member(db, member)

@app.get("/members/", response_model=List[schemas.Member])
def list_members(db: Session = Depends(get_db)):
    return crud.get_all_members(db)

@app.get("/members/{member_id}", response_model=schemas.Member)
def get_member(member_id: int, db: Session = Depends(get_db)):
    member = crud.get_member(db, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member

@app.put("/members/{member_id}", response_model=schemas.Member)
def edit_member(member_id: int, member: schemas.MemberCreate, db: Session = Depends(get_db)):
    updated = crud.update_member(db, member_id, member)
    if not updated:
        raise HTTPException(status_code=404, detail="Member not found")
    return updated

@app.delete("/members/{member_id}", status_code=204)
def remove_member(member_id: int, db: Session = Depends(get_db)):
    if not crud.delete_member(db, member_id):
        raise HTTPException(status_code=404, detail="Member not found")
    return


# === Issue/Return Books ===
@app.post("/issue/", response_model=schemas.IssueResponse, status_code=201)
def issue_book(issue: schemas.IssueBook, db: Session = Depends(get_db)):
    result = crud.issue_book(db, issue)
    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result

@app.post("/return/")
def return_book(book_id: int, member_id: int, db: Session = Depends(get_db)):
    result = crud.return_book(db, book_id, member_id)
    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result

@app.get("/issued/", response_model=List[schemas.IssuedBookResponse])
def list_issued_books(db: Session = Depends(get_db)):
    return crud.get_issued_books(db)


# === Alerts API ===
@app.get("/alerts/", response_model=List[schemas.Alert])
def view_alerts(limit: int = 10, db: Session = Depends(get_db)):
    from alert_store import get_recent_alerts
    return get_recent_alerts(db, limit)


# === Dashboard ===
@app.get("/dashboard", response_class=HTMLResponse)
def get_dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})