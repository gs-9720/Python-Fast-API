from config.database import db
from models.sub_project_models import SubProjectCreate,SubProjectPagedResponse
from serializers.subproject_serializers import subproject_dict_to_model,subproject_create_dict_to_model
import bson.json_util as json_util
from bson import ObjectId
from fastapi import HTTPException

class SubProject:
    collection = ""
    def __init__(self):
        self.collection = db["subprojects"]
    async def getAll(self,skip,limit):
        try:
            cursor = self.collection.find().limit(limit).skip(skip)
            _list = []
            for document in cursor:
                _list.append(subproject_dict_to_model(document))
            result = SubProjectPagedResponse(totalCount=cursor.count(),limit=limit,skip=skip,items=_list)
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            return subproject_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    async def getByProjectId(self, projectId):
        try:
            record = self.collection.find_one({"projectId": projectId})
            return subproject_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    async def getBySubProjectId(self, subProjectId):
        try:
            record = self.collection.find_one({"subProjectId": subProjectId})
            return subproject_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:SubProjectCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return subproject_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:SubProjectCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return subproject_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}
    async def getByProjectId(self, parentProjectID,skip,limit):
        try:
            records = self.collection.find({"parentProjectID": parentProjectID}).limit(limit).skip(skip)
            _list = []
            for record in records:
                _list.append(subproject_dict_to_model(record))
            result = SubProjectPagedResponse(totalCount=records.count(),limit=limit,skip=skip,items=_list)
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
