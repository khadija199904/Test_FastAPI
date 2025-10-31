from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from db.database import SessionLocal, engine, Base


import models.books
import schemas.schema
from models.books import book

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
@app.post("/books/", response_model=schemas.schema.add_book)
def create_book(book:schemas.schema.add_book,db: session = Depends(get_db)) :
    db_book = models.books.book(title=book.title,author=book.author)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
 
#liste les livres
@app.get("/books/{id}", response_model=schemas.schema.add_book) 
def read_book(id : int , db:session = Depends(get_db)):
    db_book = db.query(book).filter()
