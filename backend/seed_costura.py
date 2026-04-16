import asyncio
import os
import sys

# Asegurar path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.core.database import engine, SessionLocal
from app.models.product import Categoria, Producto
from app.models.inventory import Bodega

async def run_seed():
    async with SessionLocal() as db:
        # FASE A: Purgatorio Nuclear
        try:
            print("[+] Iniciando esterilización militar de la Base de Datos...")
            await db.execute(text("TRUNCATE TABLE orden_produccion CASCADE;"))
            await db.execute(text("TRUNCATE TABLE receta_pasos CASCADE;"))
            await db.execute(text("TRUNCATE TABLE receta_ingredientes CASCADE;"))
            await db.execute(text("TRUNCATE TABLE movimientos CASCADE;"))
            await db.execute(text("TRUNCATE TABLE inventarios CASCADE;"))
            await db.execute(text("TRUNCATE TABLE productos CASCADE;"))
            await db.execute(text("TRUNCATE TABLE categorias CASCADE;"))
            await db.execute(text("TRUNCATE TABLE bodegas CASCADE;"))
            await db.commit()
            print("[+] Supermercado de 'Abarrotes' fumigado con éxito.")
        except Exception as e:
            print(f"[!] Error crítico en Purgatorio: {e}")
            # Intento por si 'inventario' es singular
            try:
                await db.rollback()
                await db.execute(text("TRUNCATE TABLE orden_produccion CASCADE;"))
                await db.execute(text("TRUNCATE TABLE receta_pasos CASCADE;"))
                await db.execute(text("TRUNCATE TABLE receta_ingredientes CASCADE;"))
                await db.execute(text("TRUNCATE TABLE movimientos CASCADE;"))
                await db.execute(text("TRUNCATE TABLE inventario CASCADE;"))
                await db.execute(text("TRUNCATE TABLE productos CASCADE;"))
                await db.execute(text("TRUNCATE TABLE categorias CASCADE;"))
                await db.execute(text("TRUNCATE TABLE bodegas CASCADE;"))
                await db.commit()
            except Exception as e2:
                 print(f"[!] Error crítico 2: {e2}")
                 await db.rollback()
                 return
            
        print("[+] Creando Universo Textil...")
        
        # FASE B: Creación Logística
        b1 = Bodega(nombre="Zona de Corte y Taller (Planta Central)", ubicacion="Nave Industrial CDMX")
        b2 = Bodega(nombre="Almacén de Insumos Crudos", ubicacion="Centro Logístico")
        b3 = Bodega(nombre="Sucursal Retail (Ventas)", ubicacion="Plaza Comercial")
        db.add_all([b1, b2, b3])
        await db.commit()
        
        cat1 = Categoria(nombre="Telas de Lujo", descripcion="Rollos de fibras")
        cat2 = Categoria(nombre="Botonería y Mercería", descripcion="Insumos pequeños")
        cat3 = Categoria(nombre="Colección Caballero", descripcion="Pantalones y Camisas")
        cat4 = Categoria(nombre="Colección Dama", descripcion="Vestidos, Blusas y Faldas")
        db.add_all([cat1, cat2, cat3, cat4])
        await db.commit()
        await db.refresh(cat1)
        await db.refresh(cat2)
        await db.refresh(cat3)
        await db.refresh(cat4)
        
        # 4. Materias Primas Esenciales
        p1 = Producto(sku="TEL-LINO-BLA", nombre="Rollo de Lino Blanco", descripcion="Lino puro, ideal Verano", precio=12.50, categoria_id=cat1.id, tipo="MATERIA_PRIMA", unidad_medida="MTR", usuario_id=1)
        p2 = Producto(sku="TEL-MEZ-AZU", nombre="Fibra Mezclilla Stretch", descripcion="Alta densidad 12oz", precio=8.00, categoria_id=cat1.id, tipo="MATERIA_PRIMA", unidad_medida="MTR", usuario_id=1)
        p3 = Producto(sku="HIL-IND-NE", nombre="Hilo Industrial Poliéster (Negro)", descripcion="Bobina 5000yds", precio=3.00, categoria_id=cat2.id, tipo="MATERIA_PRIMA", unidad_medida="ROLLO", usuario_id=1)
        p4 = Producto(sku="BOT-NACA-01", nombre="Botón Concha Nácar Premium", descripcion="1 Pulgada 4 Hoyos", precio=0.10, categoria_id=cat2.id, tipo="MATERIA_PRIMA", unidad_medida="PZA", usuario_id=1)
        
        # 5. Artículos Star 
        p5 = Producto(sku="PRD-CAM-LIN", nombre="Camisa Lino Verano", descripcion="Camisa elegante y fresca slim fit", precio=45.00, categoria_id=cat3.id, tipo="PRODUCTO_TERMINADO", unidad_medida="PZA", usuario_id=1)
        p6 = Producto(sku="PRD-PANT-MEZ", nombre="Pantalón Mezclilla Urbano", descripcion="Corte recto moderno", precio=60.00, categoria_id=cat3.id, tipo="PRODUCTO_TERMINADO", unidad_medida="PZA", usuario_id=1)
        
        db.add_all([p1, p2, p3, p4, p5, p6])
        await db.commit()
        print("[+] Sistema re-sembrado Exitosamente. ERP Taller de Costura Online.")

if __name__ == "__main__":
    asyncio.run(run_seed())
