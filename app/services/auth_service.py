from fastapi import HTTPException

from app.models.users_models import UserOut
from app.repositories.users_repository import UsersRepository
from app.services.jwt_service import JwtService


class AuthService:

    def __init__(self,user_repository: UsersRepository, jwt_service: JwtService):
        self.user_repository = user_repository
        self.jwt_service = jwt_service


    async def get_user_from_token(self, authorization_header: str) -> UserOut:
        token = authorization_header.split(" ")[1] if " " in authorization_header else authorization_header
        user_id = self.jwt_service.decode_token(token)
        user = await self.user_repository.find_one(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserOut(**user,id= str(user["_id"]))

