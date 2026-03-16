from fastapi import APIRouter, status
from typing import List
from . import schemas, services

router = APIRouter(prefix="/ventas", tags=["Ventas"])

# Endpoint para registrar una venta nueva
# Uso el response_model para filtrar qué data sale al cliente
@router.post("/", response_model=schemas.VentaRead, status_code=status.HTTP_201_CREATED)
def crear_venta(venta: schemas.VentaCreate):
    # Le paso la pelota al service para que maneje la lógica pesada
    return services.procesar_venta(venta)

# Endpoint para ver el historial de ventas
@router.get("/", response_model=List[schemas.VentaRead])
def listar_ventas():
    return services.obtener_todas()