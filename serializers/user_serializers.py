def userEntity(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
        "photo": user["photo"],
        "verified": user["verified"],
        "password": user["password"],
        "createdDate": user["createdDate"],
        "updatedDate": user["updatedDate"],
        "createdBy" : user["createdBy"],
        "updatedBy" : user["updatedBy"]
    }


def userResponseEntity(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
        "photo": user["photo"],
        "createdDate": user["createdDate"],
        "updatedDate": user["updatedDate"],
        "createdBy" : user["createdBy"],
        "updatedBy" : user["updatedBy"]
    }


def embeddedUserResponse(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "photo": user["photo"]
    }


def userListEntity(users) -> list:
    return [userEntity(user) for user in users]
