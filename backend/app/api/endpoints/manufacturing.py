from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.crud import crud_manufacturing
from app.schemas.manufacturing import RecetaCreate, RecetaResponse
from app.api.deps import get_current_active_admin
from app.models.user import Usuario

router = APIRouter()

@router.post("/receta", response_model=RecetaResponse, status_code=status.HTTP_201_CREATED)
async def create_receta(receta_in: RecetaCreate, db: AsyncSession = Depends(get_db), current_user: Usuario = Depends(get_current_active_admin)):
    """Define una Bill of Materials (BOM) y los procesos para fabricar un producto (Admin)"""
    return await crud_manufacturing.create_receta_bom(db, receta=receta_in)
