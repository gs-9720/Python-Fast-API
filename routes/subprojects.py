from routes.base import InitRouting
from services.sub_project import SubProject
from models.sub_project_models import SubProjectCreate,SubProjectResponse,SubProjectPagedResponse
from models.delete_common_model import DeleteResponseModel
from models.pagination.pagination_model import PaginationInputModel
from fastapi import status
router = InitRouting('subproject').getRouter()
service = SubProject()

# retrieve
@router.get("/",status_code=status.HTTP_201_CREATED, response_model=SubProjectPagedResponse)
# @router.get("/",response_model=InventoryDto)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=SubProjectResponse)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_200_OK, response_model=SubProjectResponse)
async def add(payload:SubProjectCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=SubProjectResponse)
async def update(id : str,payload:SubProjectCreate):
    return await service.update(id,payload)
@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)

@router.get("/project-id/{projectId}",status_code=status.HTTP_200_OK, response_model=SubProjectPagedResponse)
async def get_by_project_id(projectId : str,skip=0,limit=0):
    return await service.getByProjectId(projectId,skip,limit)
