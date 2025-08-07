from fastapi import Depends

from app.repositories.tasks_repository import TasksRepository
from app.repositories.users_repository import UsersRepository
from app.services.auth_service import AuthService
from app.services.jwt_service import JwtService
from app.services.tasks_service import TasksService
from app.services.users_service import UsersService


def get_users_repo():
    return UsersRepository()

def get_jwt_service():
    return JwtService()

def get_tasks_repo():
    return TasksRepository()


def get_users_service(users_repository: UsersRepository = Depends(get_users_repo),
                      jwt_service: JwtService = Depends(get_jwt_service)):
    return UsersService(users_repository,jwt_service)

def get_tasks_service(tasks_repository: TasksRepository = Depends(get_tasks_repo)):
    return TasksService(tasks_repository)

def get_auth_service(users_repository: UsersRepository = Depends(get_users_repo),
                     jwt_service: JwtService = Depends(get_jwt_service)):
    return AuthService(users_repository,jwt_service)

