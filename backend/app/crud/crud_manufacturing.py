from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.models.manufacturing import RecetaPaso, RecetaIngrediente, OrdenProduccion
from app.schemas.manufacturing import RecetaCreate, OrdenProduccionCreate
from app.crud.crud_inventory import registrar_movimiento
from app.schemas.inventory import MovimientoCreate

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

async def crear_orden(db: AsyncSession, orden_in: OrdenProduccionCreate, usuario_id: int):
    db_obj = OrdenProduccion(
        **orden_in.model_dump(),
        usuario_id=usuario_id,
        estado="PENDIENTE"
    )
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def completar_orden(db: AsyncSession, orden_id: int, usuario_id: int):
    query = select(OrdenProduccion).where(OrdenProduccion.id == orden_id)
    result = await db.execute(query)
    orden = result.scalars().first()
    
    if not orden:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    if orden.estado != "PENDIENTE":
        raise HTTPException(status_code=400, detail="La orden ya no está pendiente")
        
    query_receta = select(RecetaIngrediente).where(RecetaIngrediente.producto_terminado_id == orden.producto_terminado_id)
    receta_res = await db.execute(query_receta)
    ingredientes = receta_res.scalars().all()
    
    if not ingredientes:
        raise HTTPException(status_code=400, detail="El producto no tiene receta (BOM)")
        
    try:
        for ing in ingredientes:
            mov_sa = MovimientoCreate(
                producto_id=ing.materia_prima_id,
                bodega_id=orden.bodega_id,
                tipo="SA",
                cantidad=ing.cantidad_requerida * orden.cantidad_a_fabricar
            )
            await registrar_movimiento(db, mov_in=mov_sa, usuario_id=usuario_id, auto_commit=False)
            
        mov_en = MovimientoCreate(
            producto_id=orden.producto_terminado_id,
            bodega_id=orden.bodega_id,
            tipo="EN",
            cantidad=orden.cantidad_a_fabricar
        )
        await registrar_movimiento(db, mov_in=mov_en, usuario_id=usuario_id, auto_commit=False)
        
        orden.estado = "COMPLETADA"
        await db.commit()
        await db.refresh(orden)
    except Exception as e:
        await db.rollback()
        raise e
        
    return orden
