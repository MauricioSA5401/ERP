from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.crud import crud_product
from app.schemas.product import ProductoCreate, ProductoUpdate, ProductoResponse
from app.api.deps import get_current_active_admin
from app.models.user import Usuario

router = APIRouter()

@router.get("/", response_model=List[ProductoResponse])
async def read_products(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """Obtener listado global de productos (Público)."""
    return await crud_product.get_productos(db, skip=skip, limit=limit)

@router.post("/", response_model=ProductoResponse, status_code=status.HTTP_201_CREATED)
async def create_product(producto_in: ProductoCreate, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Añadir un nuevo producto (Solo Admin)."""
    cat = await crud_product.get_categoria(db, producto_in.categoria_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    prod = await crud_product.get_producto_by_sku(db, producto_in.sku)
    if prod:
        raise HTTPException(status_code=400, detail="Un producto con este SKU ya existe")
    return await crud_product.create_producto(db, producto=producto_in, usuario_id=current_user.id)

@router.put("/{producto_id}", response_model=ProductoResponse)
async def update_product(producto_id: int, producto_in: ProductoUpdate, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Actualizar producto existente (Solo Admin)."""
    db_obj = await crud_product.get_producto(db, producto_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    if producto_in.categoria_id:
        cat = await crud_product.get_categoria(db, producto_in.categoria_id)
        if not cat:
            raise HTTPException(status_code=404, detail="Nueva categoría no encontrada")
    return await crud_product.update_producto(db, db_obj=db_obj, obj_in=producto_in)

@router.delete("/{producto_id}", response_model=ProductoResponse)
async def delete_product(producto_id: int, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Eliminar producto (Solo Admin)."""
    db_obj = await crud_product.delete_producto(db, producto_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_obj
