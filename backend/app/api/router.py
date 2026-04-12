from fastapi import APIRouter
from app.api.endpoints import auth, categories, products, inventory, manufacturing

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(categories.router, prefix="/categorias", tags=["categorias"])
api_router.include_router(products.router, prefix="/productos", tags=["productos"])
api_router.include_router(inventory.router_bodegas, prefix="/bodegas", tags=["bodegas"])
api_router.include_router(inventory.router_inventarios, prefix="/inventarios", tags=["inventarios"])
api_router.include_router(manufacturing.router, prefix="/fabricacion", tags=["fabricacion"])
