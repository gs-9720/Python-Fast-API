# from pymongo import MongoClient



# client = MongoClient("mongodb+srv://gauravshukla:Wsh0wbiGGPtcQdq3@cluster0.cwvwjkm.mongodb.net/?retryWrites=true&w=majority")


# db = client.todo_app

# collection_name = db["todos_app"]



from pymongo import MongoClient
from environment import settings
# from pymongo.server_api import ServerApi

uri = settings.DATABASE_URL

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.test.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

db = client.test
collection_name = db["inventories"]
User = db["users"]