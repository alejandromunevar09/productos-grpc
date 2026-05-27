#!/bin/bash
# ─────────────────────────────────────────────────────────────
# Script para compilar el archivo .proto y generar el código
# Python para el servidor y el cliente gRPC.
#
# Ejecutar desde la raíz del proyecto: bash generate_proto.sh
# Requiere: pip install grpcio-tools
# ─────────────────────────────────────────────────────────────

echo "🔧 Compilando producto.proto..."

python -m grpc_tools.protoc \
  -I./app/proto \
  --python_out=./generated \
  --grpc_python_out=./generated \
  ./app/proto/producto.proto

# Corregir el import relativo generado por protoc en Python
# (grpc_tools genera imports absolutos que deben ser relativos en paquetes)
if [[ "$OSTYPE" == "darwin"* ]]; then
  # macOS
  sed -i '' 's/import producto_pb2/from generated import producto_pb2/' ./generated/producto_pb2_grpc.py
else
  # Linux
  sed -i 's/import producto_pb2/from generated import producto_pb2/' ./generated/producto_pb2_grpc.py
fi

echo "✅ Archivos generados en ./generated/"
echo "   - producto_pb2.py      (mensajes Protobuf)"
echo "   - producto_pb2_grpc.py (stubs servidor y cliente)"
