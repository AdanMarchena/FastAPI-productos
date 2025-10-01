from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine

#Crear Tablas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de gestión de productos")
error = "Producto no encontrado"
#Dependencia de sesión
def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()

#Crear producto
@app.post("/productos/", response_model=schemas.ProductoResponse)
def create_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
  db_producto = models.Producto(**producto.model_dump())
  db.add(db_producto)
  db.commit()
  db.refresh(db_producto)

#Listar productos
@app.get("/productos/", response_model=list[schemas.ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
  return db.query(models.Producto).all()

#Obtener producto por ID
@app.get("/productos/{producto_id}", response_model=schemas.ProductoResponse)
def obtener_produto(producto_id: int, db: Session = Depends(get_db)):
  producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
  if not producto:
    raise HTTPException(status_code=404, detail=error)
  return producto

#Actualizar producto
@app.put("/productos/{prodcuto_id}", response_model=schemas.ProductoResponse)
def actualizar_producto(producto_id: int , datos: schemas.ProductoCreate, db: Session = Depends(get_db)):
  producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
  if not producto:
    raise HTTPException(status_code=404, detail=error)
  for key, value in datos.model_dump().items():
    setattr(producto, key, value)
  db.commit()
  db.refresh(producto)
  return producto

#Eliminar producto
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
  producto = db.query(models.Producto).filter(models.Producto.id == producto_id).first()
  if not producto:
    raise HTTPException(status_code=404, detail=error)
  db.delete(producto)
  db.commit()
  return {"mensaje": "Producto eliminado"}