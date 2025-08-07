from typing import List

from fastapi import Depends
from fastapi.params import Header
from fastapi.routing import APIRouter

from app.dependencies.deps import get_tasks_service, get_users_service, get_auth_service
from app.models.tasks_models import TaskModel, CreateTask
from app.services.auth_service import AuthService
from app.services.tasks_service import TasksService
from app.services.users_service import UsersService

router = APIRouter(prefix="/tasks")


@router.get("/",response_model=List[TaskModel])
async def get_tasks(tasks_service:TasksService = Depends(get_tasks_service),
                    auth_service: AuthService = Depends(get_auth_service),
                    authorization: str = Header(...)):
    user_out = await auth_service.get_user_from_token(authorization)

    tasks = await tasks_service.get_tasks(user_out.id)
    return tasks

@router.post("/",response_model=TaskModel)
async def create_task(task_create: CreateTask,
                      tasks_service:TasksService = Depends(get_tasks_service)):

    task_out = await tasks_service.create_task(task_create)
    return task_out

@router.put("/{task_id}",response_model=TaskModel)
async def update_task(task_update: TaskModel, tasks_service: TasksService = Depends(get_tasks_service)):
    task = await tasks_service.update_task(task_update)
    return task

@router.delete("/{task_id}")
async def delete_task(task_id: str, tasks_service: TasksService = Depends(get_tasks_service)):
    await tasks_service.delete_task(task_id)
    return {"message":"deleted successfully"}