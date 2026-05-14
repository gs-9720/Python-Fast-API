from models.project_users_model import ProjectUserResponse

def project_user_dict_to_model(projectUser,user):
    return ProjectUserResponse(
        id=str(projectUser.get("_id")),
        projectId=projectUser.get("projectId"),
        subProjectId=projectUser.get("subProjectId"),
        userId=projectUser.get("userId"),
        name=user.get("name"),
        email=user.get("email"),
        createdDate=projectUser.get("createdDate"),
        updatedDate=projectUser.get("updatedDate"),
        createdBy=projectUser.get("createdBy"),
        updatedBy=projectUser.get("updatedBy")
    )

def project_user_create_dict_to_model(id,projectUser,user):
    return ProjectUserResponse(
        id=str(id),
        projectId=projectUser.get("projectId"),
        subProjectId=projectUser.get("subProjectId"),
        userId=projectUser.get("userId"),
        name=user.get("name"),
        email=user.get("email"),
        createdDate=projectUser.get("createdDate"),
        updatedDate=projectUser.get("updatedDate"),
        createdBy=projectUser.get("createdBy"),
        updatedBy=projectUser.get("updatedBy")
    )