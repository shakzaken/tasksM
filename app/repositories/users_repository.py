

from typing import Optional

from bson import ObjectId

from app.db.mongo import users_collection

class UsersRepository:

    async def get_by_email(self, email: str) -> Optional[dict]:
        return await users_collection.find_one({"email": email})

    async def create_user(self, email: str, hashed_password: str) -> dict:
        user_doc = {"email": email, "hashed_password": hashed_password}
        result = await users_collection.insert_one(user_doc)
        user_doc["_id"] = result.inserted_id
        return user_doc

    async def find_one(self,user_id: str):
        return await users_collection.find_one({"_id": ObjectId(user_id)})
