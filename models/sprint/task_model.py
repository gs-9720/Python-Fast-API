from pydantic import BaseModel,Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel

class Task(BaseModel):
    sprintId : str
    taskName : str
    description : str = Field(default=None )
    status : str = Field(default=None )
    priority : str = Field(default=None )
    label : str = Field(default=None )
    attachments : list = Field(default=None )
    createdDate : datetime = Field(default=datetime.now() )
    updatedDate : datetime = Field(default=datetime.now() )
    createdBy : str = Field(default=None )
    updatedBy : str = Field(default=None )

class TaskCreate(Task):
    pass

class TaskResponse(Task):
    id:str

class TaskPagedResponse(PaginationBaseModel):
    items:list[TaskResponse]