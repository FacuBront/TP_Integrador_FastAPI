from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

# Definimos qué datos pedimos por cada producto en la venta
class VentaItem(BaseModel):
    producto_id: int = Field(..., gt=0, example=1)
    cantidad: int = Field(..., gt=0, example=2)

# Schema para el pedido de venta (lo que entra por el POST)
class VentaCreate(BaseModel):
    cliente_id: int = Field(..., gt=0, example=1)
    items: List[VentaItem] # Lista de productos y sus cantidades

# Schema para la respuesta (lo que el profe ve en el Swagger)
class VentaRead(BaseModel):
    id: int
    cliente_id: int
    items: List[VentaItem]
    total: float
    fecha: datetime