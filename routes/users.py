from routes.base import InitRouting
from models import user_model
from serializers.user_serializers import userResponseEntity
from fastapi import Depends
from middleware import OAuth2
from bson.objectid import ObjectId
from services.user import User
from fastapi import status
router = InitRouting('Users').getRouter()
service = User()
# retrieve
@router.get("/")
async def get_all_users():
    return await service.getAll()

@router.get("/{id}",status_code=status.HTTP_200_OK)
async def get(id : str):
    return await service.getById(id)
# @router.get('/me', response_model=user_model.UserResponse)
# async def get_me(user_id: str = Depends(OAuth2.require_user)):
#     user = userResponseEntity(User.find_one({'_id': ObjectId(str(user_id))}))
#     return {"status": "success", "user": user}