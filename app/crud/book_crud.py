from ..database import db
from ..models.book import Book
from bson import ObjectId

async def create_book(book: Book):
    # Convert string IDs into ObjectIds for storage
    doc = book.model_dump(exclude={"id"})
    doc["author_id"] = ObjectId(book.author_id)  # store as ObjectId
    doc["category_ids"] = [ObjectId(cid) for cid in book.category_ids]

    result = await db.books.insert_one(doc)
    book.id = str(result.inserted_id)
    return book

async def get_books():
    books = []
    async for b in db.books.find():
        b["id"] = str(b["_id"])
        b.pop("_id")
        # Convert ObjectIds back to strings for API response
        b["author_id"] = str(b["author_id"])
        b["category_ids"] = [str(cid) for cid in b["category_ids"]]
        books.append(Book(**b))
    return books
