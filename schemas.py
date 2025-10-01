from pydantic import BaseModel

class ProductoBase(BaseModel):
  nombre: str
  descripcion: str | None = None
  precio: float
  stock: int

class ProductoCreate(ProductoBase):
  pass

class ProductoResponse(ProductoBase):
  id: int

  class Config:
    orm_mode = True 