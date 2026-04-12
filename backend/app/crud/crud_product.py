from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.product import Categoria, Producto
from app.schemas.product import CategoriaCreate, CategoriaUpdate, ProductoCreate, ProductoUpdate

async def get_categorias(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(Categoria).offset(skip).limit(limit))
    return result.scalars().all()

async def create_categoria(db: AsyncSession, categoria: CategoriaCreate):
    db_obj = Categoria(**categoria.model_dump())
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def get_categoria(db: AsyncSession, categoria_id: int):
    result = await db.execute(select(Categoria).where(Categoria.id == categoria_id))
    return result.scalars().first()

async def get_categoria_by_nombre(db: AsyncSession, nombre: str):
    result = await db.execute(select(Categoria).where(Categoria.nombre == nombre))
    return result.scalars().first()

async def update_categoria(db: AsyncSession, db_obj: Categoria, obj_in: CategoriaUpdate):
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def delete_categoria(db: AsyncSession, categoria_id: int):
    db_obj = await get_categoria(db, categoria_id)
    if db_obj:
        await db.delete(db_obj)
        await db.commit()
    return db_obj

async def get_productos(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(Producto).offset(skip).limit(limit))
    return result.scalars().all()

async def get_producto(db: AsyncSession, producto_id: int):
    result = await db.execute(select(Producto).where(Producto.id == producto_id))
    return result.scalars().first()

async def get_producto_by_sku(db: AsyncSession, sku: str):
    result = await db.execute(select(Producto).where(Producto.sku == sku))
    return result.scalars().first()

async def create_producto(db: AsyncSession, producto: ProductoCreate, usuario_id: int):
    db_obj = Producto(**producto.model_dump(), usuario_id=usuario_id)
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def update_producto(db: AsyncSession, db_obj: Producto, obj_in: ProductoUpdate):
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

async def delete_producto(db: AsyncSession, producto_id: int):
    db_obj = await get_producto(db, producto_id)
    if db_obj:
        await db.delete(db_obj)
        await db.commit()
    return db_obj
