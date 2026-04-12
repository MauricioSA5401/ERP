import os
import sys
from contextlib import asynccontextmanager

# Ensure backend directory is in the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.core.config import settings
from app.core.database import get_db, engine, Base, SessionLocal
from app.api.router import api_router
from app.crud.crud_user import create_default_roles
from app.crud.crud_inventory import create_bodega_default
from app.models.product import Producto, Categoria

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Crear tablas en el inicio
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Crear roles por defecto y bodegas
    async with SessionLocal() as db:
        await create_default_roles(db)
        await create_bodega_default(db)
        
    yield

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} API"}

@app.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    try:
        # Prueba de conexión a la base de datos
        result = await db.execute(text("SELECT 1"))
        return {"status": "ok", "db": "connected"}
    except Exception as e:
        return {"status": "error", "db": str(e)}
