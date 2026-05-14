from routes.base import InitRouting
from services.project import Project
from models.project_model import ProjectModel,ProjectCreateModel,ProjectResponseModel,ProjectPagedResponse,ProjectResponseGeneric
from models.delete_common_model import DeleteResponseModel
from fastapi import status
from serializers import project_serializers
router = InitRouting('project').getRouter()
service = Project()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=ProjectPagedResponse)
# @router.get("/",response_model=InventoryDto)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectResponseGeneric)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=ProjectResponseModel)
async def add(payload:ProjectCreateModel):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectResponseModel)
async def update(id : str,payload:ProjectCreateModel):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)