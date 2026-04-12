from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.crud import crud_inventory
from app.schemas.inventory import BodegaCreate, BodegaResponse, MovimientoCreate, MovimientoResponse, InventarioResponse
from app.api.deps import get_current_active_admin
from app.models.user import Usuario

router_bodegas = APIRouter()
router_inventarios = APIRouter()

@router_bodegas.get("/", response_model=List[BodegaResponse])
async def read_bodegas(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """Obtiene el listado de todos los depósitos o bodegas."""
    return await crud_inventory.get_bodegas(db, skip=skip, limit=limit)

@router_bodegas.post("/", response_model=BodegaResponse, status_code=status.HTTP_201_CREATED)
async def create_bodega(bodega_in: BodegaCreate, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Da de alta un almacén o bodega al ERP."""
    bod = await crud_inventory.get_bodega_by_nombre(db, bodega_in.nombre)
    if bod:
        raise HTTPException(status_code=400, detail="Ya existe una bodega con este nombre")
    return await crud_inventory.create_bodega(db, bodega=bodega_in)

@router_inventarios.get("/", response_model=List[InventarioResponse])
async def read_inventarios(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """Consultar las existencias actuales de todos los productos por almacén."""
    return await crud_inventory.get_inventario_general(db, skip=skip, limit=limit)

@router_inventarios.post("/movimiento", response_model=MovimientoResponse, status_code=status.HTTP_201_CREATED)
async def create_movimiento(mov_in: MovimientoCreate, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Inyectar (EN) o sacar (SA) mercancía. Registra Bitácora y Actualiza Stock."""
    # Opcional: Se pudiera agregar validación de que exista el producto o la bodega
    return await crud_inventory.registrar_movimiento(db, mov_in, usuario_id=current_user.id)
