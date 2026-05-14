from pydantic import BaseModel
class InventoryDto(BaseModel):
    # def __init__(self, name, type, description):
    #     self.name = name
    #     self.type = type
    #     self.description = description
    class Config:
        arbitrary_types_allowed = True
    name: str
    type: str
    description : str
    image: str
    vendor : object
    created_date: str
    created_by: str
    updated_date: str
    updated_by: str
    history_data_id: str