from pydantic import BaseModel

class PaginationBaseModel(BaseModel):
    totalCount:int
    skip:int
    limit:int

class PaginationInputModel(BaseModel):
    skip:int = 0
    limit:int = 10