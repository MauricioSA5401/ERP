from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.crud import crud_product
from app.schemas.product import CategoriaCreate, CategoriaUpdate, CategoriaResponse
from app.api.deps import get_current_active_admin

router = APIRouter()

@router.get("/", response_model=List[CategoriaResponse])
async def read_categories(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """Obtener listado global de categorias (Público)."""
    return await crud_product.get_categorias(db, skip=skip, limit=limit)

@router.post("/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED)
async def create_category(categoria_in: CategoriaCreate, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_active_admin)):
    """Crear una nueva categoría (Solo Admin)."""
    categor = await crud_product.get_categoria_by_nombre(db, categoria_in.nombre)
    if categor:
        raise HTTPException(status_code=400, detail="Ya existe una categoría con este nombre")
    return await crud_product.create_categoria(db, categoria=categoria_in)

@router.put("/{categoria_id}", response_model=CategoriaResponse)
async def update_category(categoria_id: int, categoria_in: CategoriaUpdate, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_active_admin)):
    """Actualizar categoría existente (Solo Admin)."""
    db_obj = await crud_product.get_categoria(db, categoria_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return await crud_product.update_categoria(db, db_obj=db_obj, obj_in=categoria_in)

@router.delete("/{categoria_id}", response_model=CategoriaResponse)
async def delete_category(categoria_id: int, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_active_admin)):
    """Eliminar categoría (Solo Admin)."""
    db_obj = await crud_product.delete_categoria(db, categoria_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return db_obj
