

from fastapi import APIRouter, Depends, Header
from app.models.users_models import UserCreate, UserLogin, UserOut
from app.dependencies.deps import get_users_service, get_auth_service
from app.services.auth_service import AuthService
from app.services.users_service import UsersService
from fastapi.responses import JSONResponse


router = APIRouter(prefix="/users")


@router.post("/register", response_model=UserOut)
async def register(user: UserCreate, service: UsersService = Depends(get_users_service)):
    return await service.create_user(user)

@router.post("/login")
async def login(user: UserLogin, service: UsersService = Depends(get_users_service)):
    return await service.authenticate_user(user)

@router.get("/me",response_model=UserOut)
async def get_me(
    authorization: str = Header(...),
    auth_service: AuthService = Depends(get_auth_service)
):
    return await auth_service.get_user_from_token(authorization)



