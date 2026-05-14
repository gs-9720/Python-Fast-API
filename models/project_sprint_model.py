from pydantic import BaseModel, Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel

class ProjectSprint(BaseModel):
    projectId : str
    subProjectId : str = Field(default=None )
    name : str
    description: str = Field(default=None )
    startDate : datetime
    endDate : datetime
    createdDate : datetime = Field(default=datetime.now() )
    updatedDate : datetime = Field(default=datetime.now() )
    createdBy : str = Field(default=None )
    updatedBy : str = Field(default=None )

class ProjectSprintCreate(ProjectSprint):
    pass

class ProjectSprintResponse(ProjectSprint):
    id:str

class ProjectSprintPagedResponse(PaginationBaseModel):
    items:list[ProjectSprintResponse]
