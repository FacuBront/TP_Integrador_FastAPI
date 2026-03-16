from .schemas import ClienteCreate, ClienteRead
from typing import List, Optional

# Simulamos la DB con una lista en memoria (esto se borra si reinicio el server)
db_clientes: List[ClienteRead] = []
id_counter = 1

def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    # Regla de negocio: si el cliente tiene más de 100 puntos, lo marco como VIP
    vip_status = data.puntos > 100
    
    # Uso model_dump para convertir el schema a dict y desempaquetarlo
    nuevo = ClienteRead(
        id=id_counter, 
        es_vip=vip_status, 
        **data.model_dump()
    )
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo

def obtener_filtrados(nombre: Optional[str] = None, puntos_min: int = 0) -> List[ClienteRead]:
    # Empiezo con todos y voy filtrando según lo que me manden por query
    resultado = db_clientes
    if nombre:
        resultado = [c for c in resultado if nombre.lower() in c.nombre.lower()]
    if puntos_min > 0:
        resultado = [c for c in resultado if c.puntos >= puntos_min]
    return resultado