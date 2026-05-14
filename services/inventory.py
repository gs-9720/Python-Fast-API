from config.database import db
from models.inventory_model import InventoryDto
import json
import bson.json_util as json_util
from bson import ObjectId
from fastapi import HTTPException


class Inventory:
    collection = ""
    def __init__(self):
        self.collection = db["inventories"]

    def inv_serializer(self, inv) -> dict:
        inv['type'] = inv.get("type")
        inv['description'] = inv.get("description")
        inv['_id'] = str(inv['_id'] )
        # json_object = json_util.dumps(inv, indent = 4) 
        # a= InventoryDto(**inv)
        
        return inv
        # return {        
        #     # "_id": str(inv["_id"]),
        #     # # "id": inv["id"],
        #     # "name": inv["name"],
        #     inv
        # }
    def todos_serializer(self,_list) -> list:
        return [self.inv_serializer(inv) for inv in _list]
    
    async def getAll(self):
        try:
            _list = self.todos_serializer(self.collection.find())
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
        

    async def getById(self, id):
        try:
            _list = self.todos_serializer(self.collection.find({"_id": ObjectId(id)}))
            return _list
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, inventory):
        try:
            _id = self.collection.insert_one(dict(inventory))
            return self.todos_serializer(self.collection.find({"_id": _id.inserted_id}))
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self, id, inventory):
        self.collection.find_one_and_update({"_id": object(id)}, {
            "$set": dict(inventory)
        })
        return self.todos_serializer(self.collection.find({"_id": object(id)}))
