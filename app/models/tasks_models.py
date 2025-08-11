
from enum import Enum
from typing import Optional,List
from datetime import datetime

from bson import ObjectId
from pydantic import BaseModel, Field, ConfigDict

from app.models.py_object_id import PyObjectId
from app.utils.dates import dt_to_ms, ms_to_dt


class TaskStatus(Enum):
    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"





class TaskMongo(BaseModel):
    id: PyObjectId
    title: str
    description: Optional[str] = None
    due_date: int
    status: str
    user_id: PyObjectId

class TaskRedis(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    due_date: int
    status: str
    user_id: str

    @classmethod
    def from_task_mongo(cls,task_mongo: TaskMongo) -> "TaskRedis":
        return cls(
            id = str(task_mongo.id),
            title=task_mongo.title,
            description=task_mongo.description,
            due_date=task_mongo.due_date,
            status=task_mongo.status,
            user_id= str(task_mongo.user_id)
        )

    @classmethod
    def from_tasks_mongo(cls,tasks_mongo: List[TaskMongo]) -> List["TaskRedis"]:
        return [cls.from_task_mongo(task_mongo) for task_mongo in tasks_mongo]





class TaskModel(BaseModel):
    id: PyObjectId
    title: str
    description: Optional[str] = None
    due_date: datetime
    status: TaskStatus
    user_id: PyObjectId

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )

    @classmethod
    def from_task_mongo(cls, task_mongo: TaskMongo) -> "TaskModel":
        return cls(
            id= PyObjectId(task_mongo.id),
            title= task_mongo.title,
            description= task_mongo.description,
            due_date= ms_to_dt(task_mongo.due_date),
            status= TaskStatus(task_mongo.status),
            user_id= PyObjectId(task_mongo.user_id)
        )

    @classmethod
    def from_tasks_mongo(cls,tasks_mongo: List[TaskMongo]) -> List["TaskModel"]:
        return [cls.from_task_mongo(task) for task in tasks_mongo]


    @classmethod
    def from_task_redis(cls,task_redis: TaskRedis) -> "TaskModel":
        return cls(
            id=PyObjectId(task_redis.id),
            title=task_redis.title,
            description=task_redis.description,
            due_date=ms_to_dt(task_redis.due_date),
            status=TaskStatus(task_redis.status),
            user_id=PyObjectId(task_redis.user_id)
        )

    @classmethod
    def from_tasks_redis(cls,tasks_redis: List[TaskRedis]) -> List["TaskModel"]:
        return [cls.from_task_redis(task) for task in tasks_redis]


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: datetime
    status: TaskStatus
    user_id: PyObjectId = Field(..., alias="user_id")


class TaskCreateMongo(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: int
    status: str
    user_id: PyObjectId = Field(..., alias="user_id")

    @classmethod
    def from_create_task(cls,task_create: TaskCreate):
        return cls(
            title=task_create.title,
            description=task_create.description,
            due_date= dt_to_ms(task_create.due_date),
            status=task_create.status.value,
            user_id=task_create.user_id
        )







