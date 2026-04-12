from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class RecetaPaso(Base):
    """Pasos ordenados para fabricar algo (Ej. 1.Corte, 2.Costura)"""
    __tablename__ = "receta_pasos"
    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    orden = Column(Integer, nullable=False)
    instruccion = Column(String, nullable=False)

class RecetaIngrediente(Base):
    """BOM: Los insumos de materia prima que se consumen para hacer 1 producto final"""
    __tablename__ = "receta_ingredientes"
    id = Column(Integer, primary_key=True, index=True)
    producto_terminado_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    materia_prima_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    cantidad_requerida = Column(Float, nullable=False)
    
    producto_terminado = relationship("Producto", foreign_keys=[producto_terminado_id])
    materia_prima = relationship("Producto", foreign_keys=[materia_prima_id])
