# app/crud/library_register_crud.py
from bson import ObjectId
from fastapi import HTTPException
from ..models.library_register import LibraryRegister
from ..database import db

async def create_register(entry: LibraryRegister):
    # 1) Check if the referenced book exists
    book = await db.books.find_one({"_id": ObjectId(entry.book_id)})
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # 2) Check if the referenced user exists
    user = await db.users.find_one({"_id": ObjectId(entry.user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # 3) Prepare document to insert
    doc = entry.model_dump(exclude={"id"})
    doc["book_id"] = ObjectId(entry.book_id)
    doc["user_id"] = ObjectId(entry.user_id)

    # 4) Insert into MongoDB
    result = await db.library_registers.insert_one(doc)
    entry.id = str(result.inserted_id)
    return entry

async def get_registers():
    registers = []
    async for r in db.library_registers.find():
        r["id"] = str(r["_id"])
        r.pop("_id", None)
        r["book_id"] = str(r["book_id"])
        r["user_id"] = str(r["user_id"])
        registers.append(LibraryRegister(**r))
    return registers

async def get_borrow_stats():
    pipeline = [
        # Join books into library_registers
        {
            "$lookup": {
                "from": "books",
                "localField": "book_id",
                "foreignField": "_id",
                "as": "book"
            }
        },
        {"$unwind": "$book"},  # each register now has a single book

        # Join categories into books
        {
            "$lookup": {
                "from": "categories",
                "localField": "book.category_ids",
                "foreignField": "_id",
                "as": "category"
            }
        },
        {"$unwind": "$category"},

        # Group by category and book
        {
            "$group": {
                "_id": {
                    "category": "$category.name",
                    # "book": "$book.title"
                },
                "borrow_count": {"$sum": 1}
            }
        },

        # Format output nicely
        {
            "$project": {
                "_id": 0,
                "category": "$_id.category",
                # "book": "$_id.book",
                "borrow_count": 1
            }
        },

        # Sort by borrow count (desc)
        {"$sort": {"borrow_count": -1}}
    ]

    # return db.library_registers.aggregate(pipeline)
    results = []
    async for doc in db.library_registers.aggregate(pipeline):
        results.append(doc)
    return results
