from datetime import datetime
from pydantic import BaseModel, EmailStr, constr

class History(BaseModel):
    oldData : str
    newData : str
    updatedData : str
    updatedDate : datetime
    updatedBy : str


class HistoryCreate(History):
    pass

class HistoryResponse(History):
    id:str