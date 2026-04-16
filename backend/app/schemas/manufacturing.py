from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from typing import List

class RecetaIngredienteBase(BaseModel):
    materia_prima_id: int
    cantidad_requerida: float

class RecetaPasoBase(BaseModel):
    orden: int
    instruccion: str

class RecetaCreate(BaseModel):
    producto_terminado_id: int
    ingredientes: List[RecetaIngredienteBase]
    pasos: List[RecetaPasoBase]

class RecetaResponse(RecetaCreate):
    pass

class OrdenProduccionBase(BaseModel):
    producto_terminado_id: int
    bodega_id: int
    cantidad_a_fabricar: float

class OrdenProduccionCreate(OrdenProduccionBase):
    pass

class OrdenProduccionResponse(OrdenProduccionBase):
    id: int
    usuario_id: int
    estado: str
    fecha_creacion: datetime

    class Config:
        from_attributes = True
