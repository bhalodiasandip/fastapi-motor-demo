from fastapi import APIRouter
from ..models.user import User
from ..crud.user_crud import create_user, get_users

router = APIRouter(prefix="/users", tags=['Users'])

@router.get("/",response_model=list[User])
async def list_users():
    return await get_users()

@router.post("/", response_model=User)
async def add_user(user: User):
    return await create_user(user)