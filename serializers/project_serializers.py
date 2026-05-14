from models.project_model import ProjectResponseModel,ProjectResponseGeneric
from datetime import datetime

def project_dict_to_model(project):
    return ProjectResponseModel(
        id=str(project["_id"]),
        name=project["name"],
        description=project["description"],
        startDate=project["startDate"],
        clientInfo=project["clientInfo"],
        logo=project["logo"],  # Assuming you have a "logo" key in the project dictionary
        teamMembers=project["teamMembers"],
        productOwner=project["productOwner"],
        createdDate=project["createdDate"],
        updatedDate=project["updatedDate"],
        createdBy=project["createdBy"],
        updatedBy=project["updatedBy"],  # Assuming you have an "updatedby" key in the project dictionary
        settingConfiguration=project["settingConfiguration"],  # Assuming you have a "settings" key in the project dictionary
        subProjects=project["subProjects"]
    )
def project_create_dict_to_model(id,project):
    return ProjectResponseModel(
        id=str(id),
        name=project["name"],
        description=project["description"],
        startDate=project["startDate"],
        clientInfo=project["clientInfo"],
        logo=project["logo"],  # Assuming you have a "logo" key in the project dictionary
        teamMembers=project["teamMembers"],
        productOwner=project["productOwner"],
        createdDate=project["createdDate"],
        updatedDate=project["updatedDate"],
        createdBy=project["createdBy"],
        updatedBy=project["updatedBy"],  # Assuming you have an "updatedby" key in the project dictionary
        settingConfiguration=project["settingConfiguration"],  # Assuming you have a "settings" key in the project dictionary
        subProjects=project["subProjects"]
    )
def project_dict_to_gen_model(project,productOwner):
    return ProjectResponseGeneric(
        id=str(project["_id"]),
        name=project["name"],
        description=project["description"],
        startDate=project["startDate"],
        clientInfo=project["clientInfo"],
        logo=project["logo"],  # Assuming you have a "logo" key in the project dictionary
        teamMembers=project["teamMembers"],
        productOwner=productOwner,
        createdDate=project["createdDate"],
        updatedDate=project["updatedDate"],
        createdBy=project["createdBy"],
        updatedBy=project["updatedBy"],  # Assuming you have an "updatedby" key in the project dictionary
        settingConfiguration=project["settingConfiguration"],  # Assuming you have a "settings" key in the project dictionary
        subProjects=project["subProjects"]
    )