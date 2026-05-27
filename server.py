import grpc
from concurrent import futures
import sys
import os

# Agrega el directorio raíz al path para que los imports funcionen correctamente
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generated import producto_pb2_grpc
from app.services.producto_servicer import ProductoServicer
from app.database import Base, engine

# ─── Crear tablas automáticamente al iniciar el servidor ──────────────────────
Base.metadata.create_all(bind=engine)

_PORT = "50051"


def serve():
    """
    Inicia el servidor gRPC con un pool de 10 workers concurrentes.
    El servidor escucha en el puerto 50051 (convención gRPC).
    """
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    producto_pb2_grpc.add_ProductoServiceServicer_to_server(ProductoServicer(), server)

    server.add_insecure_port(f"[::]:{_PORT}")
    server.start()

    print(f"✅ Servidor gRPC corriendo en puerto {_PORT}")
    print("   Presiona CTRL+C para detener.")

    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        print("\n🛑 Servidor detenido.")
        server.stop(0)


if __name__ == "__main__":
    serve()
