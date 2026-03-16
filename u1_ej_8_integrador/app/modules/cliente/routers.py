from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import Annotated, List
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])

# Endpoint para crear. Devuelvo un 201 si sale todo bien
@router.post("/", response_model=schemas.ClienteRead, status_code=status.HTTP_201_CREATED)
def alta_cliente(cliente: schemas.ClienteCreate):
    return services.crear(cliente)

# Listado con filtros avanzados usando parámetros de Query
@router.get("/", response_model=List[schemas.ClienteRead])
def listar_clientes(
    nombre: Annotated[str | None, Query(min_length=3)] = None,
    puntos_min: Annotated[int, Query(ge=0)] = 0
):
    return services.obtener_filtrados(nombre, puntos_min)

# Detalle por ID. Si no existe, tiro un 404 de una
@router.get("/{id}", response_model=schemas.ClienteRead)
def detalle_cliente(id: Annotated[int, Path(gt=0)]):
    for c in services.db_clientes:
        if c.id == id:
            return c
    raise HTTPException(status_code=404, detail="Cliente no encontrado")