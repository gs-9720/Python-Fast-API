from models.sub_project_models import SubProjectResponse

def subproject_create_dict_to_model(id,subproject):
    return SubProjectResponse(
        id=str(id),
        parentProjectID=subproject.get("parentProjectID"),
        name=subproject.get("name"),
        description=subproject.get("description"),
        teamMembers=subproject.get("teamMembers"),
        createdDate=subproject.get("createdDate"),
        updatedDate=subproject.get("updatedDate"),
        createdBy=subproject.get("createdBy"),
        updatedBy=subproject.get("updatedBy")
    )
def subproject_dict_to_model(subproject):
    return SubProjectResponse(
        id=str(subproject.get("_id")),
        parentProjectID=subproject.get("parentProjectID"),
        name=subproject.get("name"),
        description=subproject.get("description"),
        teamMembers=subproject.get("teamMembers"),
        createdDate=subproject.get("createdDate"),
        updatedDate=subproject.get("updatedDate"),
        createdBy=subproject.get("createdBy"),
        updatedBy=subproject.get("updatedBy")
    )