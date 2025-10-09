# app/routes/library_register_routes.py
from fastapi import APIRouter
from ..models.library_register import LibraryRegister
from ..crud.library_register_crud import *

router = APIRouter(prefix="/library-registers", tags=["Library Registers"])

@router.post("/", response_model=LibraryRegister)
async def add_register(entry: LibraryRegister):
    return await create_register(entry)

@router.get("/", response_model=list[LibraryRegister])
async def list_registers():
    return await get_registers()

@router.get("/borrow-stats")
async def borrow_stats():
    return await get_borrow_stats()