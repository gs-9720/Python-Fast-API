from config.database import db
from models.product_owner_model import ProductOwnerCreate,ProductOwnerGenericResponse,ProductOwnerResponse,ProductOwnerPagedResponse
from serializers.product_owner_serializers import product_owner_create_dict_to_model,product_owner_dict_to_model
from bson import ObjectId
from fastapi import HTTPException

class ProductOwner:
    collection = ""
    def __init__(self):
        self.collection = db["productOwners"]
    async def getAll(self,skip,limit):
        try:
            cursor = self.collection.find().limit(limit).skip(skip)
            _list = []
            for document in cursor:
                _list.append(product_owner_dict_to_model(document))
            result = ProductOwnerPagedResponse(totalCount=cursor.count(),limit=limit,skip=skip,items=_list)
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            return product_owner_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:ProductOwnerCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return product_owner_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:ProductOwnerCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return product_owner_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}

