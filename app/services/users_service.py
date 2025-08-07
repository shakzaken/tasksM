

from app.repositories.users_repository import UsersRepository
from app.models.users_models import UserCreate, UserLogin
from fastapi import HTTPException
from passlib.context import CryptContext
from bson import ObjectId
from app.services.jwt_service import JwtService

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UsersService:
    def __init__(self, repo: UsersRepository, jwt_service: JwtService):
        self.repo = repo
        self.jwt_service = jwt_service

    async def create_user(self, user_data: UserCreate) -> dict:
        existing = await self.repo.get_by_email(user_data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")
        hashed_pw = pwd_context.hash(user_data.password)
        user = await self.repo.create_user(user_data.email, hashed_pw)
        return {"id": str(user["_id"]), "email": user["email"]}

    async def authenticate_user(self, login_data: UserLogin) -> dict:
        user = await self.repo.get_by_email(login_data.email)
        if not user or not pwd_context.verify(login_data.password, user["hashed_password"]):
            raise HTTPException(status_code=401, detail="Invalid credentials")

        token = self.jwt_service.create_token(str(user["_id"]))
        return {"access_token": token, "token_type": "bearer"}


