from ..database import db
from ..models.user import User

async def get_users():
    users = []
    async for u in db.users.find():
        u["id"] = str(u["_id"])
        u.pop("_id")
        users.append(User(**u))
    return users

async def create_user(user: User):
    result = await db.users.insert_one(user.model_dump(exclude={"_id"})) 
    user.id = str(result.inserted_id)
    return user