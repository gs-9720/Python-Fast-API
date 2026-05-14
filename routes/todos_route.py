# from fastapi import APIRouter

# from models.todos_model import Todo
# from config.database import collection_name

# from schemas.todos_schema import todos_serializer, todo_serializer
# from bson import ObjectId

# todo_api_router = APIRouter()

# # retrieve
# @todo_api_router.get("/")
# async def get_todos():
#     # print(collection_name)
#     todos = todos_serializer(collection_name.find())
#     # todos = todos_serializer([])
#     return todos
