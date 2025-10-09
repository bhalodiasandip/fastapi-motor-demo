from ..models.category import Category
from ..database import db

async def create_category(category: Category):
    result = await db.categories.insert_one(category.model_dump(exclude={"id"}))
    category.id = str(result.inserted_id)
    return category

async def get_categories():
    categories = []
    async for c in db.categories.find():
        c["id"] = str(c["_id"])
        c.pop("_id")
        categories.append(Category(**c))
    return categories