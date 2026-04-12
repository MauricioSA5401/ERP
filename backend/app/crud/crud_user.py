from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import Usuario, Rol
from app.schemas.user import UserCreate
from app.core.security import get_password_hash

async def get_user_by_email(db: AsyncSession, email: str) -> Usuario | None:
    result = await db.execute(select(Usuario).where(Usuario.email == email))
    return result.scalars().first()

async def create_user(db: AsyncSession, user: UserCreate) -> Usuario:
    # Por defecto asignar rol_id=2 (usuario) asumiendo que 1 es admin
    hashed_password = get_password_hash(user.password)
    db_user = Usuario(email=user.email, hashed_password=hashed_password, rol_id=2)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def get_role_by_name(db: AsyncSession, nombre: str) -> Rol | None:
    result = await db.execute(select(Rol).where(Rol.nombre == nombre))
    return result.scalars().first()

async def create_default_roles(db: AsyncSession):
    roles = ["admin", "usuario"]
    for role_name in roles:
        existing_role = await get_role_by_name(db, role_name)
        if not existing_role:
            db_role = Rol(nombre=role_name)
            db.add(db_role)
    await db.commit()
