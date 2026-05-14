def todo_serializer(todo) -> dict:
    return {
        "_id": str(todo["_id"]),
        "id": todo["id"],
        "name": todo["name"],

    }

def todos_serializer(todos) -> list:
    return [todo_serializer(todo) for todo in todos]