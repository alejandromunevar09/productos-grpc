from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class ProductoModel(Base):
    """
    Entidad ORM Producto.
    SQLAlchemy mapea esta clase a la tabla 'productos' de forma automática.
    """

    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(300), nullable=True)
    precio = Column(Float, nullable=False)
