from fastapi import APIRouter, status
from app.modules.producto import services as prod_service, schemas as prod_schema
from app.modules.cliente import services as cli_service, schemas as cli_schema
from app.modules.categoria import services as cat_service, schemas as cat_schema

router = APIRouter(prefix="/dev", tags=["Herramientas de Desarrollo"])

@router.post("/seed", status_code=status.HTTP_201_CREATED)
def cargar_datos_prueba():
    # Como la DB está en memoria (listas), cada vez que guardamos el código se borra todo.
    # Este endpoint lo hice para 'sembrar' datos básicos y no perder tiempo haciendo POSTs manuales.
    
    # 1. Cargamos Categorías básicas
    # Uso los servicios de cada módulo para que la lógica de IDs sea consistente
    cat_service.crear(cat_schema.CategoriaCreate(codigo="MUE-01", descripcion="Muebles de Oficina"))
    cat_service.crear(cat_schema.CategoriaCreate(codigo="ELE-01", descripcion="Electrónica General"))
    
    # 2. Cargamos Productos iniciales
    # Al usar el service, me aseguro de que el stock y el precio pasen por las validaciones de Pydantic
    prod_service.crear(prod_schema.ProductoCreate(
        nombre="Silla Ergonómica", 
        categoria="MUE-01", 
        precio=250.0, 
        stock=20, 
        stock_minimo=5
    ))
    prod_service.crear(prod_schema.ProductoCreate(
        nombre="Monitor 24 Pulgadas", 
        categoria="ELE-01", 
        precio=450.0, 
        stock=10, 
        stock_minimo=2
    ))
    
    # 3. Cargamos Clientes de prueba
    # Fíjese que el service de cliente ya va a calcular si son VIP basándose en los puntos que les paso
    cli_service.crear(cli_schema.ClienteCreate(nombre="Facundo Pro", email="facu@test.com", puntos=150))
    cli_service.crear(cli_schema.ClienteCreate(nombre="Juan Perez", email="juan@test.com", puntos=20))

    return {"message": "Base de datos (en memoria) cargada con éxito. ¡Ya podés probar las ventas!"}