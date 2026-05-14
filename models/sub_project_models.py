from pydantic import BaseModel, Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel
class SubProject(BaseModel):
    parentProjectID:str
    name : str
    description: str = Field(default=None )
    teamMembers:list = Field(default=None )
    createdDate : datetime = Field(default=datetime.now() )
    updatedDate : datetime = Field(default=datetime.now() )
    createdBy : str = Field(default=None )
    updatedBy : str = Field(default=None )

class SubProjectCreate(SubProject):
    pass

class SubProjectResponse(SubProject):
    id: str

class SubProjectPagedResponse(PaginationBaseModel):
    items : list[SubProjectResponse]
