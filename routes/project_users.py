from routes.base import InitRouting
from models.project_users_model import ProjectUserResponse,ProjectUserCreate,ProjectUsersPagedResponse
from services.project_users_service import ProjectUsers
from models.delete_common_model import DeleteResponseModel
from fastapi import status
router = InitRouting('project-users').getRouter()
service = ProjectUsers()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=ProjectUsersPagedResponse)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectUserResponse)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=ProjectUserResponse)
async def add(payload:ProjectUserCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectUserResponse)
async def update(id : str,payload:ProjectUserCreate):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)

@router.get("/project-id/{projectId}",status_code=status.HTTP_200_OK, response_model=ProjectUsersPagedResponse)
async def get_by_project_id(projectId : str,skip:int=0,limit:int=10):
    return await service.getByProjectId(projectId,skip,limit)

@router.get("/sub-project-id/{subProjectId}",status_code=status.HTTP_200_OK, response_model=ProjectUsersPagedResponse)
async def get_by_sub_project_id(subProjectId : str,skip:int=0,limit:int=10):
    return await service.getBySubProjectId(subProjectId,skip,limit)

