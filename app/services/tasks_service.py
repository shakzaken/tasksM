import logging

from fastapi import HTTPException

from app.models.tasks_models import CreateTask, TaskModel
from app.repositories.tasks_repository import TasksRepository
from pymongo.errors import PyMongoError


logger = logging.getLogger("bookhub")

class TasksService:


    def __init__(self,tasks_repository: TasksRepository):
        self.tasks_repository = tasks_repository


    async def get_tasks(self,user_id: str):
        tasks = await self.tasks_repository.get_tasks(user_id)
        return tasks

    async def create_task(self,create_task: CreateTask):
        try:
            task_out = await self.tasks_repository.create_task(create_task)
            return task_out
        except PyMongoError:
            logger.exception("Failed to create task")
            raise HTTPException(500,"Internal server error")

    async def update_task(self,task_update: TaskModel):
        try:
            updated_task = await self.tasks_repository.update_task(task_update)
            return updated_task
        except PyMongoError:
            logger.exception("Failed to updated task")
            raise HTTPException(500,"Internal server error")

    async def delete_task(self,task_id: str):
        try:
            await self.tasks_repository.delete_task(task_id)
        except PyMongoError:
            logger.exception("Failed to delete task")
            raise HTTPException(500, "Internal server error")
