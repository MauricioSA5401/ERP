from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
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

class OrdenProduccion(Base):
    """Orden transaccional para el Taller"""
    __tablename__ = "orden_produccion"
    id = Column(Integer, primary_key=True, index=True)
    producto_terminado_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    bodega_id = Column(Integer, ForeignKey("bodegas.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    cantidad_a_fabricar = Column(Float, nullable=False)
    estado = Column(String, default="PENDIENTE")  # PENDIENTE, COMPLETADA
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    producto_terminado = relationship("Producto", foreign_keys=[producto_terminado_id])
    bodega = relationship("Bodega")
    usuario = relationship("Usuario")
