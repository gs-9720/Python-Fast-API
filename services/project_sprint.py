from config.database import db
from models.project_sprint_model import ProjectSprintCreate,ProjectSprintPagedResponse
from serializers.project_sprint_serializers import project_sprint_create_dict_to_model,project_sprint_dict_to_model
import bson.json_util as json_util
from bson import ObjectId
from fastapi import HTTPException

class ProjectSprint:
    collection = ""
    def __init__(self):
        self.collection = db["projectSprint"]
    async def getAll(self,skip,limit):
        try:
            cursor = self.collection.find().limit(limit).skip(skip)
            _list = []
            for document in cursor:
                _list.append(project_sprint_dict_to_model(document))
            result = ProjectSprintPagedResponse(totalCount=cursor.count(),limit=limit,skip=skip,items=_list)
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            return project_sprint_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:ProjectSprintCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return project_sprint_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:ProjectSprintCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return project_sprint_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}
    async def getByProjectId(self, projectId):
        try:
            records = self.collection.find({"projectId": projectId})
            _list = []
            for record in records:
                _list.append(project_sprint_dict_to_model(record))
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getBySubProjectId(self, subProjectId):
        try:
            records = self.collection.find({"subProjectId": subProjectId})
            _list = []
            for record in records:
                _list.append(project_sprint_dict_to_model(record))
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 

