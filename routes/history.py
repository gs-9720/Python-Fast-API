from routes.base import InitRouting
from services.history import History
from models.history_model import HistoryCreate,HistoryResponse
from models.delete_common_model import DeleteResponseModel
from fastapi import status
router = InitRouting('history').getRouter()
service = History()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=list[HistoryResponse])
# @router.get("/",response_model=InventoryDto)
async def get_all():
    return await service.getAll()

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=HistoryResponse)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=HistoryResponse)
async def add(payload:HistoryCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=HistoryResponse)
async def update(id : str,payload:HistoryCreate):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)
