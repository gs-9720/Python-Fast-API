from models.history_model import HistoryResponse

def history_dict_to_model(history):
    return HistoryResponse(
        id = str(history.get("_id")),
        oldData = str(history.get("oldData")),
        newData = str(history.get("newData")),
        updatedData = str(history.get("updatedData")),
        updatedBy = str(history.get("updatedBy"))
    )
    

def history_create_dict_to_model(id,history):
    return HistoryResponse(
        id = str(id),
        oldData = str(history.get("oldData")),
        newData = str(history.get("newData")),
        updatedData = str(history.get("updatedData")),
        updatedBy = str(history.get("updatedBy"))
    )
    