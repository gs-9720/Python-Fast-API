from config.database import db
from bson import ObjectId
from serializers.user_serializers import userResponseEntity
class User:
    collection = ""
    def __init__(self):
        self.collection = db["users"]
    async def getAll(self):
        users = list()
        for item in self.collection.find():
            users.append(userResponseEntity(item))
        return users
    
    async def getById(self,id):
        record = self.collection.find_one({"_id":ObjectId(id)})
        return userResponseEntity(record)
        
    