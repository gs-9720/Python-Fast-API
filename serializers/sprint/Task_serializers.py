from models.sprint.task_model import TaskResponse

def task_dict_to_model(task):
    return TaskResponse(
        id = str(task.get("_id")),
        sprintId = task.get("sprintId"),
        taskName = task.get("taskName"),
        description = task.get("description"),
        status = task.get("status"),
        priority = task.get("priority"),
        label = task.get("label"),
        attachments = task.get("attachments"),
        createdDate = task.get("createdDate"),
        updatedDate = task.get("updatedDate"),
        createdBy = task.get("createdBy"),
        updatedBy = task.get("updatedBy")
    )
    

def task_create_dict_to_model(id,task):
    return TaskResponse(
        id = str(id),
        sprintId = task.get("sprintId"),
        taskName = task.get("taskName"),
        description = task.get("description"),
        status = task.get("status"),
        priority = task.get("priority"),
        label = task.get("label"),
        attachments = task.get("attachments"),
        createdDate = task.get("createdDate"),
        updatedDate = task.get("updatedDate"),
        createdBy = task.get("createdBy"),
        updatedBy = task.get("updatedBy")
    )
    