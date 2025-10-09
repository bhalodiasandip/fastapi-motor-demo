from ..models.author import Author
from ..database import db

async def create_author(author: Author):
    result = await db.authors.insert_one(author.model_dump(exclude={"id"}))
    author.id = str(result.inserted_id)
    return author

async def get_authors():
    authors = []
    async for a in db.authors.find():
        a["id"] = str(a["_id"])
        a.pop("_id")
        authors.append(Author(**a))
    return authors
