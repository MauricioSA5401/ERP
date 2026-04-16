from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.models.inventory import Bodega, Inventario, Movimiento
from app.schemas.inventory import BodegaCreate, MovimientoCreate

async def get_bodegas(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(Bodega).offset(skip).limit(limit))
    return result.scalars().all()

async def create_bodega(db: AsyncSession, bodega: BodegaCreate):
    db_obj = Bodega(**bodega.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def get_bodega_by_nombre(db: AsyncSession, nombre: str):
    result = await db.execute(select(Bodega).where(Bodega.nombre == nombre))
    return result.scalars().first()

async def create_bodega_default(db: AsyncSession):
    bodega = await get_bodega_by_nombre(db, "Bodega Central")
    if not bodega:
        bodega = Bodega(nombre="Bodega Central", ubicacion="Matriz")
        db.add(bodega)
        await db.commit()

async def get_inventario_general(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(Inventario).offset(skip).limit(limit))
    return result.scalars().all()

async def registrar_movimiento(db: AsyncSession, mov_in: MovimientoCreate, usuario_id: int, auto_commit: bool = True):
    from app.models.product import Producto
    
    prod_check = await db.execute(select(Producto).where(Producto.id == mov_in.producto_id))
    if not prod_check.scalars().first():
        raise HTTPException(status_code=404, detail="El producto especificado no existe en el catálogo")
        
    bod_check = await db.execute(select(Bodega).where(Bodega.id == mov_in.bodega_id))
    if not bod_check.scalars().first():
        raise HTTPException(status_code=404, detail="La bodega especificada no existe")

    # Retrieve existing inventario or create new one
    query = select(Inventario).where(
        (Inventario.producto_id == mov_in.producto_id) & 
        (Inventario.bodega_id == mov_in.bodega_id)
    )
    result = await db.execute(query)
    inv = result.scalars().first()

    if not inv:
        if mov_in.tipo == "SA":
            raise HTTPException(status_code=400, detail="No puedes registrar salida de un producto físico inexistente")
        inv = Inventario(producto_id=mov_in.producto_id, bodega_id=mov_in.bodega_id, cantidad=0)
        db.add(inv)
    
    # Check bounds
    if mov_in.tipo == "SA" and inv.cantidad < mov_in.cantidad:
        raise HTTPException(status_code=400, detail="Stock insuficiente en bodega")
    
    # Mod mathematics
    if mov_in.tipo == "EN":
        inv.cantidad += mov_in.cantidad
    elif mov_in.tipo == "SA":
        inv.cantidad -= mov_in.cantidad
    elif mov_in.tipo == "AJ":
        inv.cantidad = mov_in.cantidad
    else:
        raise HTTPException(status_code=400, detail="Tipo de movimiento inválido (Usa EN, SA o AJ)")
    
    # Save the log
    movimiento = Movimiento(
        producto_id=mov_in.producto_id,
        bodega_id=mov_in.bodega_id,
        usuario_id=usuario_id,
        tipo=mov_in.tipo,
        cantidad=mov_in.cantidad
    )
    db.add(movimiento)
    if auto_commit:
        await db.commit()
        await db.refresh(movimiento)
    return movimiento
