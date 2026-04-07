from fastapi import APIRouter
from schemas.book_schema import Book
from services.book_service import *

router = APIRouter()

# GET/All books
@router.get("/books")
def list_books():
    return get_all_books_service()

# POST - CREATE BOOK
@router.post("/books")
def create_book(book: Book):
    return create_book_service(book)
    
# GET - BOOK BY ID
@router.get("/books/{book_id}")
def get_book(book_id: str):
    return get_book_by_id_service(book_id)

# UPDATE
@router.put("/books/{book_id}")
def update_book(book_id: str, book: Book):
    return update_book_service(book_id, book)

# DELETE
@router.delete("/books/{book_id}")
def delete_book(book_id: str):
    return delete_book_service(book_id)
