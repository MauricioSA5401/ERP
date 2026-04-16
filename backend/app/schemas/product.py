from pydantic import BaseModel
from typing import Optional

class CategoriaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None

class CategoriaResponse(CategoriaBase):
    id: int
    
    class Config:
        from_attributes = True

class ProductoBase(BaseModel):
    sku: str
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    categoria_id: int
    tipo: str = "PRODUCTO_TERMINADO"
    unidad_medida: str = "PZA"

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    sku: Optional[str] = None
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio: Optional[float] = None
    categoria_id: Optional[int] = None
    tipo: Optional[str] = None
    unidad_medida: Optional[str] = None

class ProductoResponse(ProductoBase):
    id: int
    usuario_id: int
    
    class Config:
        from_attributes = True
