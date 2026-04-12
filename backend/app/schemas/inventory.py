from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class BodegaBase(BaseModel):
    nombre: str
    ubicacion: Optional[str] = None

class BodegaCreate(BodegaBase):
    pass

class BodegaResponse(BodegaBase):
    id: int
    class Config:
        from_attributes = True

class InventarioResponse(BaseModel):
    id: int
    producto_id: int
    bodega_id: int
    cantidad: float
    class Config:
        from_attributes = True

class MovimientoCreate(BaseModel):
    producto_id: int
    bodega_id: int
    tipo: str = Field(..., description="EN=Entrada, SA=Salida")
    cantidad: float = Field(..., gt=0, description="Cantidad positiva del movimiento")

class MovimientoResponse(BaseModel):
    id: int
    producto_id: int
    bodega_id: int
    usuario_id: int
    tipo: str
    cantidad: float
    fecha: datetime
    class Config:
        from_attributes = True
