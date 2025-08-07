import logging

from bson import ObjectId
from pymongo.errors import PyMongoError

from app.db.mongo import tasks_collection
from app.models.tasks_models import TaskModel, CreateTask

logger = logging.getLogger("bookhub")

class TasksRepository:


    async def get_tasks(self,user_id: str):
        tasks = []
        user_objectid = ObjectId(user_id)
        tasks_cursor =  tasks_collection.find({"user_id":user_objectid})
        async for task_doc in tasks_cursor:
            tasks.append(TaskModel(**task_doc))
        return tasks

    async def create_task(self, task:CreateTask):
        task_dict = task.model_dump()
        result = await tasks_collection.insert_one(task_dict)
        task_dict["_id"] = str(result.inserted_id)
        task_dict["user_id"] = str(task_dict["user_id"])
        task_out = TaskModel(**task_dict)
        return task_out

    async def update_task(self, task_model: TaskModel):
        task_dict = task_model.model_dump()
        task_dict["status"] = task_dict["status"].value
        del task_dict["id"]
        await tasks_collection.update_one(
            {"_id": ObjectId(task_model.id)},
            {"$set":task_dict}
        )
        task_out = TaskModel(**task_model.model_dump(by_alias=True))
        return task_out


    async def delete_task(self,task_id: str):
        task_objid = ObjectId(task_id)
        return  tasks_collection.delete_one({"_id":task_objid})



