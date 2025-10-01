# API de gestión de productos📦

Este proyecto es una **API REST** desarrollada con **FastAPI** y **Python**, que permite gestionar productos en una base de datos.
El objetivo es practicar el desarrollo de APIs modernas y el uso de bases de datos desde Python.

---

## 🚀Tecnologías usadas
- [Python 3.12.6](https://python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](hgttps://uvicorn.org/) - Servidor ASGI
- [Pydantic](https://docs.pydantic.dev/)
- [Sqlite] - Base de datos

---

## ⚙️Instalación

Clona este repositorio:
```bash
git clone https://github.com/AdanMarchena/FastAPI-productos.git
cd <ruta a tu repoitorio
```
Crea y activa un entorno virtual
```bash
python -m venv venv
.\venv\Script\activate # en windows
source venv/bin/activate # en Linux/Mac
```
Instala dependencias
```bash
pip install -r requeriments.txt
```
## ▶️Uso
Ejecuta el servidor
```bash
uvicorn main:app --reload
```
La documentación interactiva estará disponible en :
Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

## 📂Estructura del proyecto
API_GESTION_PRODUCTOS/

  ├── main.py                # Punto de entrada de la API
  
  ├── models.py              # Modelos de datos
  
      (Pydantic / ORM)
      
  ├── database.py            # Base de datos local
  
  ├── schemas.py             # Esquema de la tabla de la base de datos
  
  ├── requeriments.txt       # Dependencias
  
  ├──.gitignore
  
  ├── README.md


## ✨Posibles mejoras
- Implementar autenticación de usuarios.
- Crear pruebas automatizadas con pytest.
- Desplegar en un servicio en la nube (Render, Railway, etc.)
- Agregar migraciones de base de datos (ej: Alembic)

## 👨🏻‍💻Autor
Desarrollado por **Adán Marchena** como proyecto de práctica con Python y FastAPI
