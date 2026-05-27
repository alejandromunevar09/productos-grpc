@echo off
REM ─────────────────────────────────────────────────────────────
REM Script para compilar producto.proto en Windows
REM Ejecutar desde la raíz del proyecto: generate_proto.bat
REM ─────────────────────────────────────────────────────────────

echo Compilando producto.proto...

python -m grpc_tools.protoc ^
  -I./app/proto ^
  --python_out=./generated ^
  --grpc_python_out=./generated ^
  ./app/proto/producto.proto

REM Corregir import en el archivo grpc generado
powershell -Command "(Get-Content ./generated/producto_pb2_grpc.py) -replace 'import producto_pb2', 'from generated import producto_pb2' | Set-Content ./generated/producto_pb2_grpc.py"

echo.
echo Archivos generados en .\generated\
echo   - producto_pb2.py
echo   - producto_pb2_grpc.py
