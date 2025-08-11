import logging
from typing import Dict

from fastapi import HTTPException
from redis.asyncio import Redis

from app.models.tasks_models import TaskCreateMongo, TaskModel , TaskCreate, TaskRedis
from app.repositories.tasks_repository import TasksRepository
from pymongo.errors import PyMongoError


logger = logging.getLogger("bookhub")

class TasksService:


    def __init__(self,tasks_repository: TasksRepository,redis_client:Redis):
        self.tasks_repository = tasks_repository
        self.redis_client = redis_client


    async def get_tasks(self,user_id: str):

        tasks_ids = await self.redis_client.smembers(f"user:{user_id}/tasks")
        if not tasks_ids:
            return []
            #todo handle this
        keys = [f"task:{task_id}" for task_id in tasks_ids]
        values = await self.redis_client.mget(*keys)
        tasks_redis = [TaskRedis.model_validate_json(task) for task in values]
        tasks_models = TaskModel.from_tasks_redis(tasks_redis)
        return tasks_models

    async def create_task(self,create_task: TaskCreate):
        try:
            task_create_mongo = TaskCreateMongo.from_create_task(create_task)
            task_mongo = await self.tasks_repository.create_task(task_create_mongo)
            task_redis = TaskRedis.from_task_mongo(task_mongo)
            pipe = self.redis_client.pipeline()

            pipe.set(f"task:{task_redis.id}",task_redis.model_dump_json())
            pipe.sadd(f'user:{task_redis.user_id}/tasks',task_redis.id)
            await pipe.execute()
            task_model = TaskModel.from_task_redis(task_redis)
            return task_model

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

    async def delete_task(self,task_id: str,user_id:str):
        try:
            await self.tasks_repository.delete_task(task_id)
            await self.redis_client.srem(f'user:{user_id}/tasks',task_id)
        except PyMongoError:
            logger.exception("Failed to delete task")
            raise HTTPException(500, "Internal server error")




