from routes.base import InitRouting
from models.project_sprint_model import ProjectSprintCreate,ProjectSprintResponse,ProjectSprintPagedResponse
from services.project_sprint import ProjectSprint
from models.delete_common_model import DeleteResponseModel
from fastapi import status
from serializers import project_serializers
router = InitRouting('project-sprint').getRouter()
service = ProjectSprint()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=ProjectSprintPagedResponse)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectSprintResponse)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=ProjectSprintResponse)
async def add(payload:ProjectSprintCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=ProjectSprintResponse)
async def update(id : str,payload:ProjectSprintCreate):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)

@router.get("/project-id/{projectId}",status_code=status.HTTP_200_OK, response_model=list[ProjectSprintResponse])
async def get_by_project_id(projectId : str):
    return await service.getByProjectId(projectId)

@router.get("/sub-project-id/{subProjectId}",status_code=status.HTTP_200_OK, response_model=list[ProjectSprintResponse])
async def get_by_project_id(subProjectId : str):
    return await service.getBySubProjectId(subProjectId)