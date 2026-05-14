from models.product_owner_model import ProductOwnerGenericResponse,ProductOwnerResponse

def product_owner_dict_to_model(productOwner):
    return ProductOwnerResponse(
        id=str(productOwner.get("_id")),
        userEmail=productOwner.get("userEmail"),
        userName=productOwner.get("userName"),
        projectID=productOwner.get("projectID"),
        position=productOwner.get("position")
    )
def product_owner_create_dict_to_model(id,productOwner):
    return ProductOwnerResponse(
        id=str(id),
        userEmail=productOwner.get("userEmail"),
        userName=productOwner.get("userName"),
        projectID=productOwner.get("projectID"),
        position=productOwner.get("position")
    )

def product_owner_dict_to_gen_model(productOwner):
    return ProductOwnerGenericResponse(
        id=str(productOwner.get("_id")),
        email=productOwner.get("userEmail"),
        name=productOwner.get("userName")
    )