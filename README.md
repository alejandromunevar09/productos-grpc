# API gRPC — Productos
> Actividad Sumativa | Unidad 4 | Arquitectura de Aplicaciones Web

## Stack Tecnológico

| Componente | Tecnología | Justificación |
|---|---|---|
| Protocolo | gRPC + HTTP/2 | Alto rendimiento, comunicación binaria tipada |
| Serialización | Protocol Buffers (proto3) | Mensajes compactos, contratos explícitos |
| ORM | SQLAlchemy 2.0 | Sin SQL manual, gestión automática de tablas |
| Base de datos | SQLite (local) | Cero configuración |
| Pruebas | Python Client / Postman gRPC | Verificación de todos los métodos CRUD |

## Arquitectura del Proyecto

```
productos-grpc/
├── app/
│   ├── database.py                    ← Conexión SQLAlchemy
│   ├── models/
│   │   └── producto.py                ← Entidad ORM → tabla 'productos'
│   ├── repositories/
│   │   └── producto_repository.py     ← Capa de Acceso a Datos (DAL)
│   ├── services/
│   │   └── producto_servicer.py       ← Implementación del servicio gRPC
│   └── proto/
│       └── producto.proto             ← Contrato del servicio (IDL)
├── generated/                         ← Código generado por protoc (NO editar)
│   ├── __init__.py
│   ├── producto_pb2.py                ← Clases de mensajes Protobuf
│   └── producto_pb2_grpc.py          ← Stubs de servidor y cliente
├── server.py                          ← Punto de entrada del servidor gRPC
├── client.py                          ← Cliente de prueba
├── generate_proto.sh                  ← Script de compilación (macOS/Linux)
├── generate_proto.bat                 ← Script de compilación (Windows)
├── requirements.txt
├── .gitignore
└── README.md
```

**Flujo de comunicación:**
```
client.py → stub (generado) → HTTP/2 → server.py → ProductoServicer → Repository → SQLite
```

## Instalación y Ejecución

### Paso 1 — Entorno virtual y dependencias

```bash
python3 -m venv venv
source venv/bin/activate          # macOS/Linux
venv\Scripts\activate             # Windows

pip install -r requirements.txt
```

### Paso 2 — Compilar el archivo .proto (genera los stubs)

```bash
# macOS/Linux:
bash generate_proto.sh

# Windows:
generate_proto.bat
```

Esto genera `generated/producto_pb2.py` y `generated/producto_pb2_grpc.py`.

### Paso 3 — Iniciar el servidor

```bash
python server.py
# ✅ Servidor gRPC corriendo en puerto 50051
```

### Paso 4 — Ejecutar el cliente de prueba (en otra terminal)

```bash
python client.py
```

## Códigos de Estado gRPC

| Código | Número | Cuándo se usa en este servicio |
|---|---|---|
| `OK` | 0 | Operación completada correctamente |
| `NOT_FOUND` | 5 | Producto no encontrado por ID |
| `INVALID_ARGUMENT` | 3 | Nombre vacío o precio ≤ 0 |
| `INTERNAL` | 13 | Error inesperado del servidor |

## Probar con Postman (gRPC)

Postman soporta gRPC desde su versión 10+:

1. **New Request → gRPC**
2. URL: `localhost:50051`
3. **Import .proto file**: seleccionar `app/proto/producto.proto`
4. Seleccionar método (Create, Get, List, Update, Delete)
5. Enviar payload JSON equivalente al mensaje proto

## Comparación con REST y GraphQL

| Característica | REST | GraphQL | gRPC |
|---|---|---|---|
| Protocolo | HTTP/1.1 | HTTP/1.1 | HTTP/2 |
| Formato | JSON (texto) | JSON (texto) | Protobuf (binario) |
| Contrato | OpenAPI/Swagger | Esquema GQL | .proto (IDL) |
| Rendimiento | Medio | Medio | Alto |
| Streaming | Limitado | Subscriptions | Nativo (4 tipos) |
| Mejor para | API pública, web | Consultas flexibles | Microservicios internos |
