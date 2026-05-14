from config.database import db
from models.history_model import HistoryCreate
from serializers.history_serializers import history_create_dict_to_model,history_dict_to_model
import bson.json_util as json_util
from bson import ObjectId
from fastapi import HTTPException


class History:
    collection = ""
    def __init__(self):
        self.collection = db["history"]
    async def getAll(self):
        try:
            _list = []
            for document in self.collection.find():
                _list.append(history_dict_to_model(document))
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            return history_dict_to_model(record)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    # post
    async def add(self, payload:HistoryCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return history_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:HistoryCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return history_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}

