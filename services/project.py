from config.database import db
from models.project_model import  ProjectModel,ProjectResponseModel,ProjectCreateModel,ProjectPagedResponse
from serializers.project_serializers import project_dict_to_model,project_create_dict_to_model,project_dict_to_gen_model
from serializers.product_owner_serializers import product_owner_dict_to_gen_model
import json
import bson.json_util as json_util
from bson import ObjectId
from fastapi import HTTPException
from environment import settings
import websockets
import asyncio


class Project:
    collection = ""
    def __init__(self):
        self.collection = db["projects"]
    async def send_message_to_websocket(self,message:str):
        async with websockets.connect(settings.WEB_SOCKET_ENDPOINT) as websocket:
            await websocket.send(message)
    async def getAll(self,skip,limit):
        try:
            _list = []
            cursor = self.collection.aggregate([
                {   
                    '$lookup': {
                        'from': 'productOwners',
                        'let': { 'productOwnerIdStr': '$productOwner' },  # Store userId as a string
                        'pipeline': [
                            {
                                '$match': {
                                    '$expr': {
                                        '$eq': [ '$_id', { '$toObjectId': '$$productOwnerIdStr' } ]  # Convert userId to ObjectId
                                    }
                                }
                            }
                        ],
                        'as': 'joinedResult'
                    }
                }
            ])
            
            # Iterate through the aggregation cursor
            for document in cursor:
                # You should have user data from the '$lookup' operation in the 'joinedResult' field
                product_owner = document.get('joinedResult')[0] if len(document.get('joinedResult')) > 0 else None
                if product_owner:
                    productOwnerModel = product_owner_dict_to_gen_model(product_owner)
                    _list.append(project_dict_to_gen_model(document,productOwnerModel))
                else:
                    _list.append(project_dict_to_gen_model(document, None))
            result = ProjectPagedResponse(totalCount=len(_list),limit=limit,skip=skip,items=_list[skip:limit])
            return result
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    async def getById(self, id):
        try:
            cursor = self.collection.aggregate([
                {
                     '$match': {
                        '_id': ObjectId(id) # Match the document with the given item_id
                          }
                    },
                {   
                    '$lookup': {
                        'from': 'productOwners',
                        'let': { 'productOwnerIdStr': '$productOwner' },  # Store userId as a string
                        'pipeline': [
                            {
                                '$match': {
                                    '$expr': {
                                        '$eq': [ '$_id', { '$toObjectId': '$$productOwnerIdStr' } ]  # Convert userId to ObjectId
                                    }
                                }
                            }
                        ],
                        'as': 'joinedResult'
                    }
                }
            ])
            item = list(cursor)
            if not item:
                raise HTTPException(status_code=404, detail={"success": False, "message": "Item not found"})
            joined_data = item[0]['joinedResult'][0] if len(item[0]['joinedResult']) > 0 else None
            if joined_data:
                record = project_dict_to_gen_model(item[0], product_owner_dict_to_gen_model(joined_data))
            else:
                record = project_dict_to_gen_model(item[0], None)
            return record
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:ProjectCreateModel):
        try:
            res = self.collection.insert_one(dict(payload))
            await self.send_message_to_websocket("Project Created with id "+str(res.inserted_id))
            return project_create_dict_to_model(res.inserted_id,dict(payload))
            # return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:ProjectCreateModel):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return project_dict_to_model(res)
       #  return self.todos_serializer(self.collection.find({"_id": object(id)}))
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}

