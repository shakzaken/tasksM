import logging
from typing import List

from bson import ObjectId
from pymongo.errors import PyMongoError

from app.db.mongo import tasks_collection
from app.models.tasks_models import TaskModel, TaskCreateMongo , TaskMongo

logger = logging.getLogger("bookhub")

class TasksRepository:


    async def get_tasks(self,user_id: str) -> List[TaskMongo]:
        tasks = []
        user_objectid = ObjectId(user_id)
        tasks_cursor =  tasks_collection.find({"user_id":user_objectid})
        async for task_doc in tasks_cursor:
            tasks.append(TaskMongo(id=task_doc["_id"],**task_doc))
        return tasks

    async def create_task(self, task:TaskCreateMongo) -> TaskMongo:
        task_dict = task.model_dump()
        await tasks_collection.insert_one(task_dict)
        task_mongo = TaskMongo(id=task_dict["_id"],**task_dict)
        return task_mongo

    async def update_task(self, task_model: TaskMongo):
        task_dict = task_model.model_dump()

        await tasks_collection.update_one(
            {"_id": task_model._id},
            {"$set":task_dict}
        )

        return task_model


    async def delete_task(self,task_id: str):
        task_objid = ObjectId(task_id)
        return  tasks_collection.delete_one({"_id":task_objid})



