from fastapi import APIRouter
from ..crud.category_crud import get_categories, create_category
from ..models.category import Category

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/", response_model=list[Category])
async def list_categories():
    return await get_categories()

@router.post("/", response_model=Category)
async def insert_category(category: Category):
    return await create_category(category)