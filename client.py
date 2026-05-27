"""
Cliente de prueba para el servidor gRPC de Productos.
Ejecutar DESPUÉS de que el servidor esté corriendo: python server.py
Uso: python client.py
"""
import grpc
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generated import producto_pb2, producto_pb2_grpc
from google.protobuf import empty_pb2

SERVIDOR = "localhost:50051"


def run():
    # Conexión al servidor gRPC (canal inseguro — sin TLS, para desarrollo)
    with grpc.insecure_channel(SERVIDOR) as channel:
        stub = producto_pb2_grpc.ProductoServiceStub(channel)

        print("\n" + "═" * 55)
        print("  PRUEBAS CRUD — gRPC ProductoService")
        print("═" * 55)

        # ── 1. CREATE ──────────────────────────────────────────────
        print("\n[1] CREATE — Crear productos")
        p1 = stub.Create(producto_pb2.CreateProductoRequest(
            nombre="Laptop Dell XPS 15",
            descripcion="32GB RAM, SSD 1TB, Intel i9",
            precio=4500000.0,
        ))
        print(f"    ✅ Creado: id={p1.id}, nombre='{p1.nombre}', precio=${p1.precio:,.2f}")

        p2 = stub.Create(producto_pb2.CreateProductoRequest(
            nombre="Monitor LG 27\" 4K",
            descripcion="Panel IPS, 144Hz, HDR600",
            precio=1800000.0,
        ))
        print(f"    ✅ Creado: id={p2.id}, nombre='{p2.nombre}', precio=${p2.precio:,.2f}")

        # ── 2. LIST ────────────────────────────────────────────────
        print("\n[2] LIST — Listar todos los productos")
        lista = stub.List(empty_pb2.Empty())
        for p in lista.items:
            print(f"    • id={p.id} | {p.nombre} | ${p.precio:,.2f}")

        # ── 3. GET ─────────────────────────────────────────────────
        print(f"\n[3] GET — Obtener producto id={p1.id}")
        producto = stub.Get(producto_pb2.ProductoId(id=p1.id))
        print(f"    ✅ {producto.nombre} — {producto.descripcion} — ${producto.precio:,.2f}")

        # ── 4. GET NOT FOUND ───────────────────────────────────────
        print("\n[4] GET — Buscar producto inexistente (id=9999)")
        try:
            stub.Get(producto_pb2.ProductoId(id=9999))
        except grpc.RpcError as e:
            print(f"    ⚠️  Código: {e.code().name} — {e.details()}")

        # ── 5. UPDATE ──────────────────────────────────────────────
        print(f"\n[5] UPDATE — Actualizar precio del producto id={p1.id}")
        actualizado = stub.Update(producto_pb2.UpdateProductoRequest(
            id=p1.id,
            precio=3999000.0,
        ))
        print(f"    ✅ Nuevo precio: ${actualizado.precio:,.2f}")

        # ── 6. DELETE ──────────────────────────────────────────────
        print(f"\n[6] DELETE — Eliminar producto id={p2.id}")
        eliminado = stub.Delete(producto_pb2.ProductoId(id=p2.id))
        print(f"    ✅ Eliminado: '{eliminado.nombre}'")

        # ── 7. LIST FINAL ──────────────────────────────────────────
        print("\n[7] LIST FINAL — Verificar estado de la BD")
        lista_final = stub.List(empty_pb2.Empty())
        for p in lista_final.items:
            print(f"    • id={p.id} | {p.nombre} | ${p.precio:,.2f}")

        print("\n" + "═" * 55)
        print("  ✅ Todas las pruebas CRUD completadas exitosamente")
        print("═" * 55 + "\n")


if __name__ == "__main__":
    run()
