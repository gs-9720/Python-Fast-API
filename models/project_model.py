from pydantic import BaseModel,Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel
from models.product_owner_model import ProductOwnerGenericResponse
class ProjectModel(BaseModel):
    name : str
    description  : str
    startDate : datetime
    clientInfo: str  = Field(default=None )
    logo : str  = Field(default=None )
    teamMembers : list  = Field(default=None )
    productOwner : str  = Field(default=None )
    createdDate: datetime  = Field(default=datetime.now() )
    updatedDate: datetime  = Field(default=datetime.now() )
    createdBy :str  = Field(default=None )
    updatedBy : str  = Field(default=None )
    settingConfiguration: str  = Field(default=None )
    subProjects : list  = Field(default=None )


class ProjectCreateModel(ProjectModel):
    pass


class ProjectResponseModel(ProjectModel):
    id:str
    
class ProjectResponseGeneric(ProjectResponseModel):
    productOwner:ProductOwnerGenericResponse = Field(default=None )
class ProjectPagedResponse(PaginationBaseModel):
    items : list[ProjectResponseGeneric]