from config.database import db
from models.sprint.task_model import TaskCreate,TaskPagedResponse
from serializers.sprint.Task_serializers import task_create_dict_to_model,task_dict_to_model
from bson import ObjectId
from fastapi import HTTPException

class SprintTask:
    collection = ""
    def __init__(self):
        self.collection = db["sprintTask"]
    async def getAll(self,skip,limit):
        try:
            cursor = self.collection.find().limit(limit).skip(skip)
            _list = []
            for document in cursor:
                _list.append(task_dict_to_model(document))
            result = TaskPagedResponse(totalCount=cursor.count(),limit=limit,skip=skip,items=_list)
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            return task_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:TaskCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return task_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:TaskCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return task_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}
    async def getBySprintId(self, sprintId):
        try:
            records = self.collection.find({"sprintId": sprintId})
            _list = []
            for record in records:
                _list.append(task_dict_to_model(record))
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 

