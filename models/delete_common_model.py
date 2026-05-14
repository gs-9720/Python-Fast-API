from pydantic import BaseModel

class DeleteResponseModel(BaseModel):
    success:bool
    id:str