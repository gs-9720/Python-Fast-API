from pydantic import BaseModel,Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel

class ProjectUser(BaseModel):
    projectId : str
    subProjectId :str = Field(default=None)
    userId :str
    createdDate :datetime = Field(default=datetime.now())
    updatedDate :datetime = Field(default=datetime.now())
    createdBy :str = Field(default=None)
    updatedBy :str = Field(default=None)

class ProjectUserCreate(ProjectUser):
    pass

class ProjectUserResponse(ProjectUser):
    id:str
    name:str
    email:str

class ProjectUsersPagedResponse(PaginationBaseModel):
    items : list[ProjectUserResponse]