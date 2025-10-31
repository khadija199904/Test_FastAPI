from fastapi import FastAPI, Depends
from sqlalchemy.orm import session
from api_project.db.database import SessionLocal, engine, Base
from api_project.models import books
from api_project.schemas import schema
from .models.books import book

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db() :
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#   Cration livres
@app.post("/books/", response_model=schema.add_book)
def create_book(book:schema.add_book,db: session = Depends(get_db)) :
    db_book = books.book(title=book.title,author=book.author)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
 
#liste les livres
@app.get("/books/{id}", response_model=schema.add_book) 
def read_book(id : int , db:session = Depends(get_db)):
    db_book = db.query(book).filter()
