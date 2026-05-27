from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.producto import ProductoModel


class ProductoRepository:
    """
    Capa de Acceso a Datos.
    Abstrae las operaciones SQLAlchemy del resto de la aplicación.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, producto_id: int) -> Optional[ProductoModel]:
        return self.db.query(ProductoModel).filter(
            ProductoModel.id == producto_id
        ).first()

    def get_all(self) -> List[ProductoModel]:
        return self.db.query(ProductoModel).all()

    def create(self, nombre: str, descripcion: str, precio: float) -> ProductoModel:
        producto = ProductoModel(nombre=nombre, descripcion=descripcion, precio=precio)
        self.db.add(producto)
        self.db.commit()
        self.db.refresh(producto)
        return producto

    def update(
        self,
        producto_id: int,
        nombre: Optional[str] = None,
        descripcion: Optional[str] = None,
        precio: Optional[float] = None,
    ) -> Optional[ProductoModel]:
        producto = self.get_by_id(producto_id)
        if not producto:
            return None
        if nombre:
            producto.nombre = nombre
        if descripcion:
            producto.descripcion = descripcion
        if precio and precio > 0:
            producto.precio = precio
        self.db.commit()
        self.db.refresh(producto)
        return producto

    def delete(self, producto_id: int) -> Optional[ProductoModel]:
        producto = self.get_by_id(producto_id)
        if not producto:
            return None
        self.db.delete(producto)
        self.db.commit()
        return producto
