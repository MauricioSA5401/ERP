from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.models.manufacturing import RecetaPaso, RecetaIngrediente
from app.schemas.manufacturing import RecetaCreate

async def create_receta_bom(db: AsyncSession, receta: RecetaCreate):
    # Opcionalmente se debería validar que la materia prima y el producto existen y son del tipo adecuado.
    
    # 1. Guardar ingredientes (BOM)
    for ing in receta.ingredientes:
        db_ing = RecetaIngrediente(
            producto_terminado_id=receta.producto_terminado_id,
            materia_prima_id=ing.materia_prima_id,
            cantidad_requerida=ing.cantidad_requerida
        )
        db.add(db_ing)
    
    # 2. Guardar Pasos de Producción
    for paso in receta.pasos:
        db_paso = RecetaPaso(
            producto_id=receta.producto_terminado_id,
            orden=paso.orden,
            instruccion=paso.instruccion
        )
        db.add(db_paso)
        
    await db.commit()
    return receta
