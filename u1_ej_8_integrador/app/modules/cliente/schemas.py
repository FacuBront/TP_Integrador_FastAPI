from pydantic import BaseModel, Field, EmailStr
from typing import Optional

# Definición base para no repetir código
class ClienteBase(BaseModel):
    # El nombre tiene que tener al menos 3 caracteres
    nombre: str = Field(..., min_length=3, example="Facundo")
    # Valido que el mail tenga formato real
    email: EmailStr = Field(..., example="facu@ejemplo.com")
    # Los puntos no pueden ser negativos, arranca en 0
    puntos: int = Field(default=0, ge=0)
    activo: bool = True

# Este lo uso para el POST, pide los datos de la base
class ClienteCreate(ClienteBase):
    pass

# Este es el que devuelvo. Le agrego el ID y el campo calculado
class ClienteRead(ClienteBase):
    id: int
    es_vip: bool # Lógica: si tiene muchos puntos es VIP