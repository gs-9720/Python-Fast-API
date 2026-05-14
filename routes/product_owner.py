from routes.base import InitRouting
from models.product_owner_model import ProductOwnerResponse,ProductOwnerCreate,ProductOwnerPagedResponse
from models.delete_common_model import DeleteResponseModel
from services.product_owner import ProductOwner
from fastapi import status
from serializers import project_serializers
router = InitRouting('project-owner').getRouter()
service = ProductOwner()

# retrieve
@router.get("/",status_code=status.HTTP_200_OK, response_model=ProductOwnerPagedResponse)
async def get_all(skip:int=0,limit:int=10):
    return await service.getAll(skip,limit)

# retrieve
@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=ProductOwnerResponse)
async def get(id : str):
    return await service.getById(id)

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=ProductOwnerResponse)
async def add(payload:ProductOwnerCreate):
    return await service.add(payload)

@router.put("/{id}",status_code=status.HTTP_200_OK, response_model=ProductOwnerResponse)
async def update(id : str,payload:ProductOwnerCreate):
    return await service.update(id,payload)

@router.delete("/{id}",status_code=status.HTTP_200_OK, response_model=DeleteResponseModel)
async def delete(id : str):
    return await service.delete(id)