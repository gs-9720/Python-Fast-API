from models.project_sprint_model import ProjectSprintResponse

def project_sprint_dict_to_model(projectSprint):
    return ProjectSprintResponse(
        id = str(projectSprint.get("_id")),
        projectId = projectSprint.get("projectId"),
        subProjectId = projectSprint.get("subProjectId"),
        name = projectSprint.get("name"),
        description = projectSprint.get("description"),
        startDate = projectSprint.get("startDate"),
        endDate = projectSprint.get("endDate"),
        createdDate = projectSprint.get("createdDate"),
        updatedDate = projectSprint.get("updatedDate"),
        createdBy = projectSprint.get("createdBy"),
        updatedBy = projectSprint.get("updatedBy")
    )

def project_sprint_create_dict_to_model(id,projectSprint):
    return ProjectSprintResponse(
        id = str(id),
        projectId = projectSprint.get("projectId"),
        subProjectId = projectSprint.get("subProjectId"),
        name = projectSprint.get("name"),
        description = projectSprint.get("description"),
        startDate = projectSprint.get("startDate"),
        endDate = projectSprint.get("endDate"),
        createdDate = projectSprint.get("createdDate"),
        updatedDate = projectSprint.get("updatedDate"),
        createdBy = projectSprint.get("createdBy"),
        updatedBy = projectSprint.get("updatedBy")
    )
