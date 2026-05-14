from routes.base import InitRouting
from models.sprint.task_model import TaskResponse,TaskCreate,TaskPagedResponse
from services.sprint_task import SprintTask
from models.delete_common_model import DeleteResponseModel
from fastapi import status
router = InitRouting('sprint-task').getRouter()
service = SprintTask()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=TaskPagedResponse)
# @router.get("/",response_model=InventoryDto)
async def get_all():
    return await service.getAll()

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=TaskResponse)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)
@router.get("/sprint-id/{sprintId}",status_code=status.HTTP_200_OK, response_model=list[TaskResponse])
async def get_by_sprint_id(sprintId : str):
    return await service.getBySprintId(sprintId)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=TaskResponse)
async def add(payload:TaskCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=TaskResponse)
async def update(id : str,payload:TaskCreate):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)