from fastapi import APIRouter
from ..models.book import Book
from ..crud.book_crud import create_book, get_books

router = APIRouter(prefix="/books", tags=["Books"])

@router.post("/", response_model=Book)
async def add_book(book: Book):
    return await create_book(book)

@router.get("/", response_model=list[Book])
async def list_books():
    return await get_books()