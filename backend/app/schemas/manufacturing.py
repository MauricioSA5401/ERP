from pydantic import BaseModel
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
