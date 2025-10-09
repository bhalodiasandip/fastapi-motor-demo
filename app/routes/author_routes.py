from fastapi import APIRouter
from ..crud.author_crud import get_authors, create_author
from ..models.author import Author

router = APIRouter(prefix="/authors", tags=["Authors"])

@router.get("/", response_model=list[Author])
async def list_authors():
    return await get_authors()

@router.post("/", response_model=Author)
async def add_author(author: Author):
    return await create_author(author)