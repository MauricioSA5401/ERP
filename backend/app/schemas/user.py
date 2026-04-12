from pydantic import BaseModel, EmailStr
from typing import Optional

# Propiedades compartidas
class UserBase(BaseModel):
    email: EmailStr
    is_active: Optional[bool] = True

# Propiedades para creación
class UserCreate(UserBase):
    password: str

# Propiedades para lectura (retorno de API)
class UserSchema(UserBase):
    id: int
    rol_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class RolSchema(BaseModel):
    id: int
    nombre: str

    class Config:
        from_attributes = True
