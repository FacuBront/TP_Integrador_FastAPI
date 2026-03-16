from .schemas import VentaCreate, VentaRead, VentaItem
from app.modules.producto import services as producto_service
from app.modules.cliente import services as cliente_service
from fastapi import HTTPException, status
from typing import List
from datetime import datetime

db_ventas: List[VentaRead] = []
id_counter = 1

def procesar_venta(data: VentaCreate) -> VentaRead:
    global id_counter
    
    # 1. Validar que el cliente exista antes de seguir
    # Recorro la lista de clientes del otro módulo para encontrarlo
    cliente = None
    for c in cliente_service.db_clientes:
        if c.id == data.cliente_id:
            cliente = c
            break
    
    if not cliente:
        raise HTTPException(status_code=404, detail="Error: El cliente no existe")

    # 2. Validar productos y calcular el total de la factura
    total_venta = 0.0
    items_verificados = []
    
    for item in data.items:
        # Busco el producto usando el service de productos [cite: 49]
        prod = producto_service.obtener_por_id(item.producto_id)
        
        if not prod:
            raise HTTPException(status_code=404, detail=f"Producto ID {item.producto_id} no encontrado")
        
        # Regla de negocio: Si no hay stock suficiente, reboto la venta
        if prod.stock < item.cantidad:
            raise HTTPException(
                status_code=400, 
                detail=f"Stock insuficiente para {prod.nombre}. Disponible: {prod.stock}"
            )
            
        total_venta += prod.precio * item.cantidad
        
        # 3. Descontar stock del producto (Persistencia en memoria)
        prod.stock -= item.cantidad
        items_verificados.append(item)

    # 4. Lógica de Fidelización: El cliente suma el 10% de su compra en puntos
    puntos_ganados = int(total_venta * 0.1)
    cliente.puntos += puntos_ganados
    
    # Actualizar si es VIP basándome en los nuevos puntos
    if cliente.puntos > 100:
        cliente.es_vip = True

    # 5. Guardar la venta final
    nueva_venta = VentaRead(
        id=id_counter,
        cliente_id=data.cliente_id,
        items=items_verificados,
        total=round(total_venta, 2),
        fecha=datetime.now()
    )
    
    db_ventas.append(nueva_venta)
    id_counter += 1
    return nueva_venta

def obtener_todas() -> List[VentaRead]:
    return db_ventas