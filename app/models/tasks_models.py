
from enum import Enum
from typing import Optional
from datetime import datetime

from bson import ObjectId
from pydantic import BaseModel, Field, ConfigDict

from app.models.py_object_id import PyObjectId


class TaskStatus(Enum):
    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"


class TaskModel(BaseModel):
    id: PyObjectId = Field(...,alias="_id")
    title: str
    description: Optional[str] = None
    due_date: datetime
    status: TaskStatus
    user_id: PyObjectId = Field(...,alias="user_id")


    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId:str}
    )

class CreateTask(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: datetime
    status: TaskStatus
    user_id: PyObjectId = Field(..., alias="user_id")

    class Config:
        json_encoders = {ObjectId: str}
        use_enum_values = True





