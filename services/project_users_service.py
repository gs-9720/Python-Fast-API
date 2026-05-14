from config.database import db
from models.project_users_model import ProjectUserCreate,ProjectUsersPagedResponse
from serializers.project_users_serializers import project_user_create_dict_to_model,project_user_dict_to_model
from bson import ObjectId
from fastapi import HTTPException

class ProjectUsers:
    collection = ""
    def __init__(self):
        self.collection = db["projectUsers"]
    async def getAll(self,skip,limit):
        try:
            _list = []
            # Perform the aggregation with $lookup to join data from the 'users' collection
            cursor = self.collection.aggregate([
                {
                    '$lookup': {
                        'from': 'users',
                        'let': { 'userIdStr': '$userId' },  # Store userId as a string
                        'pipeline': [
                            {
                                '$match': {
                                    '$expr': {
                                        '$eq': [ '$_id', { '$toObjectId': '$$userIdStr' } ]  # Convert userId to ObjectId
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
                user_data = document.get('joinedResult')[0] if 'joinedResult' in document else None
                _list.append(project_user_dict_to_model(document, user_data))
            total_count = len(_list)
            return ProjectUsersPagedResponse(items=_list[skip:limit],skip=skip,limit=limit,totalCount=total_count)

        except Exception as error:
            raise HTTPException(status_code=404, detail={"success": False, "message": "Item not found"})
    async def getById(self, id):
        try:
            record = self.collection.find_one({"_id": ObjectId(id)})
            user = await self.userService.getById(record.get("userId"))
            return project_user_dict_to_model(record,user)
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"})    
    # post
    async def add(self, payload:ProjectUserCreate):
        try:
            res = self.collection.insert_one(dict(payload))
            return project_user_create_dict_to_model(res.inserted_id,dict(payload),{})
        except Exception as error:
            raise HTTPException(status_code=404, detail={"success":False,"message" :"Item not found"}) 
    
    async def update(self,id, payload:ProjectUserCreate):
        res = self.collection.find_one_and_update({"_id": ObjectId(id)}, {
            "$set": dict(payload)
        })
        return project_user_dict_to_model(res)
    
    async def delete(self,id):
        res = self.collection.delete_one({"_id": ObjectId(id)})
        if res.deleted_count >0:
            return {"success":True ,"id":id}
        return {"success":False,"id":id}
    async def getByProjectId(self, projectId,skip,limit):
        try:
            _list = []
            # Perform the aggregation with $lookup to join data from the 'users' collection
            cursor = self.collection.aggregate([
                {
                    '$lookup': {
                        'from': 'users',
                        'let': { 'userIdStr': '$userId' },  # Store userId as a string
                        'pipeline': [
                            {
                                '$match': {
                                    '$expr': {
                                        '$eq': [ '$_id', { '$toObjectId': '$$userIdStr' } ]  # Convert userId to ObjectId
                                    }
                                }
                            }
                        ],
                        'as': 'joinedResult'
                    }
                },
                {
                '$match': {
                    'projectId': projectId  # Filter by projectId
                }
                 }
            ])
            # Iterate through the aggregation cursor
            for document in cursor:
                # You should have user data from the '$lookup' operation in the 'joinedResult' field
                user_data = document.get('joinedResult')[0] if 'joinedResult' in document else None
                _list.append(project_user_dict_to_model(document, user_data))

            total_count = len(_list)
            return ProjectUsersPagedResponse(items=_list[skip:limit],skip=skip,limit=limit,totalCount=total_count)

        except Exception as error:
            raise HTTPException(status_code=404, detail={"success": False, "message": "Item not found"})
        

    async def getBySubProjectId(self, subProjectId,skip,limit):
        try:
            _list = []
            # Perform the aggregation with $lookup to join data from the 'users' collection
            cursor = self.collection.aggregate([
                {
                    '$lookup': {
                        'from': 'users',
                        'let': { 'userIdStr': '$userId' },  # Store userId as a string
                        'pipeline': [
                            {
                                '$match': {
                                    '$expr': {
                                        '$eq': [ '$_id', { '$toObjectId': '$$userIdStr' } ]  # Convert userId to ObjectId
                                    }
                                }
                            }
                        ],
                        'as': 'joinedResult'
                    }
                },
                {
                '$match': {
                    'subProjectId': subProjectId  # Filter by subProjectId
                }
                 }
            ])
            # Iterate through the aggregation cursor
            for document in cursor:
                # You should have user data from the '$lookup' operation in the 'joinedResult' field
                user_data = document.get('joinedResult')[0] if 'joinedResult' in document else None
                _list.append(project_user_dict_to_model(document, user_data))

            total_count = len(_list)
            return ProjectUsersPagedResponse(items=_list[skip:limit],skip=skip,limit=limit,totalCount=total_count)

        except Exception as error:
            raise HTTPException(status_code=404, detail={"success": False, "message": "Item not found"})    

