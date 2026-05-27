import grpc
from generated import producto_pb2, producto_pb2_grpc
from google.protobuf import empty_pb2

from app.database import SessionLocal
from app.repositories.producto_repository import ProductoRepository


def _to_proto(modelo) -> producto_pb2.Producto:
    """Convierte un ProductoModel ORM en un mensaje Protobuf Producto."""
    return producto_pb2.Producto(
        id=modelo.id,
        nombre=modelo.nombre,
        descripcion=modelo.descripcion or "",
        precio=modelo.precio,
    )


class ProductoServicer(producto_pb2_grpc.ProductoServiceServicer):
    """
    Implementación del servicio gRPC ProductoService.
    Cada método corresponde a una operación CRUD definida en producto.proto.
    Los códigos de estado gRPC reemplazan a los códigos HTTP (NOT_FOUND, OK, etc.)
    """

    # ── CREATE ────────────────────────────────────────────────────────────────
    def Create(self, request, context):
        if not request.nombre or request.precio <= 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("El nombre es requerido y el precio debe ser mayor a cero.")
            return producto_pb2.Producto()

        db = SessionLocal()
        try:
            repo = ProductoRepository(db)
            producto = repo.create(
                nombre=request.nombre,
                descripcion=request.descripcion,
                precio=request.precio,
            )
            return _to_proto(producto)
        except Exception as e:
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error interno: {str(e)}")
            return producto_pb2.Producto()
        finally:
            db.close()

    # ── GET (by ID) ───────────────────────────────────────────────────────────
    def Get(self, request, context):
        db = SessionLocal()
        try:
            repo = ProductoRepository(db)
            producto = repo.get_by_id(request.id)
            if not producto:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Producto con id={request.id} no encontrado.")
                return producto_pb2.Producto()
            return _to_proto(producto)
        finally:
            db.close()

    # ── LIST (all) ────────────────────────────────────────────────────────────
    def List(self, request, context):
        db = SessionLocal()
        try:
            repo = ProductoRepository(db)
            productos = repo.get_all()
            return producto_pb2.ProductoList(
                items=[_to_proto(p) for p in productos]
            )
        finally:
            db.close()

    # ── UPDATE ────────────────────────────────────────────────────────────────
    def Update(self, request, context):
        db = SessionLocal()
        try:
            repo = ProductoRepository(db)
            producto = repo.update(
                producto_id=request.id,
                nombre=request.nombre or None,
                descripcion=request.descripcion or None,
                precio=request.precio if request.precio > 0 else None,
            )
            if not producto:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Producto con id={request.id} no encontrado.")
                return producto_pb2.Producto()
            return _to_proto(producto)
        except Exception as e:
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error interno: {str(e)}")
            return producto_pb2.Producto()
        finally:
            db.close()

    # ── DELETE ────────────────────────────────────────────────────────────────
    def Delete(self, request, context):
        db = SessionLocal()
        try:
            repo = ProductoRepository(db)
            producto = repo.delete(request.id)
            if not producto:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Producto con id={request.id} no encontrado.")
                return producto_pb2.Producto()
            return _to_proto(producto)
        finally:
            db.close()
