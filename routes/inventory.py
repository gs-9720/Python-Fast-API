from routes.base import InitRouting
from services.inventory import Inventory
from models.inventory_model import InventoryDto
router = InitRouting('inventory').getRouter()
service = Inventory()

# retrieve
@router.get("/")
# @router.get("/",response_model=InventoryDto)
async def get_all_inventory():
    return await service.getAll()

# retrieve
@router.get("/{id}")
async def get_inventory(id : str):
    return await service.getById(id)

@router.post("/")
async def add_inventory(inventory):
    return await service.add(inventory)

@router.put("/{id}")
async def update_inventory(id : str ,inventory):
    return await service.update(inventory)
