from pydantic import BaseModel,EmailStr, Field
from datetime import datetime
from models.pagination.pagination_model import PaginationBaseModel

class ProductOwner(BaseModel):
    userEmail : EmailStr
    userName : str = Field(default=None )
    projectID : str
    position : str


class ProductOwnerCreate(ProductOwner):
    pass

class ProductOwnerResponse(ProductOwner):
    id:str

class ProductOwnerPagedResponse(PaginationBaseModel):
    items: list[ProductOwnerResponse]
class ProductOwnerGenericResponse(BaseModel):
    id:str
    name:str
    email:str