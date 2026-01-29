# Architecture & Project Structure

## Project Overview

```
Fleet Management API
├── Specification-Driven Development (SDD)
├── Python 3.11+ with FastAPI
├── MongoDB NoSQL Database
└── Production-Ready Implementation
```

## Project Directory Structure

```
assigment_1/
│
├── 📋 SPECIFICATIONS (Source of Truth)
│   ├── specs/
│   │   ├── constitution.md          # Coding standards & principles
│   │   ├── data_model.md            # MongoDB schema design
│   │   ├── spec.md                  # API specification
│   │   ├── plan.md                  # Development plan
│   │   ├── tasks.md                 # Task breakdown (28 tasks)
│   │   └── README.md                # (in progress)
│   │
│   └── contracts/
│       └── openapi.yaml             # OpenAPI 3.0 specification
│
├── 🔧 SOURCE CODE
│   └── src/
│       ├── __init__.py              # Package initialization
│       ├── main.py                  # FastAPI application entry point
│       ├── config.py                # Configuration management
│       │
│       ├── database/                # Database connection layer
│       │   ├── __init__.py
│       │   └── connection.py        # MongoDB connection & indexing
│       │
│       ├── routes/                  # API endpoints
│       │   ├── __init__.py
│       │   ├── vehicles.py          # Vehicle CRUD endpoints
│       │   └── health.py            # Health check endpoint
│       │
│       ├── schemas/                 # Data validation & serialization
│       │   ├── __init__.py
│       │   └── vehicle.py           # Pydantic models
│       │
│       ├── models/                  # (Future) Business logic models
│       │   └── __init__.py
│       │
│       └── utils/                   # (Future) Utility functions
│           └── __init__.py
│
├── 🧪 TESTING
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py              # Pytest configuration & fixtures
│       └── test_vehicles.py         # Vehicle endpoint tests (40+ tests)
│
├── 🐳 CONTAINERIZATION
│   ├── Dockerfile                   # Application container definition
│   ├── docker-compose.yaml          # Multi-service orchestration
│   │                                # (MongoDB + API)
│   │
│   ├── requirements.txt             # Python dependencies
│   └── .env.example                 # Environment template
│
├── 📖 DOCUMENTATION
│   ├── README.md                    # Complete user guide
│   ├── IMPLEMENTATION_SUMMARY.md    # What was built
│   ├── QUICK_START.md               # Quick reference
│   ├── ARCHITECTURE.md              # This file
│   ├── .gitignore                   # Git configuration
│   └── (This is you're reading)
│
└── 📊 CONFIGURATION
    ├── .env.example                 # Environment variables template
    └── .gitignore                   # Git ignore rules
```

---

## Technical Architecture

### Layers Overview

```
┌─────────────────────────────────────────────────┐
│         CLIENT / EXTERNAL SYSTEM                │
│  (Browser, Mobile App, Third-party API, etc)   │
└──────────────────┬──────────────────────────────┘
                   │ HTTP/REST
                   ▼
┌─────────────────────────────────────────────────┐
│        FASTAPI PRESENTATION LAYER               │
│  ┌─────────────────────────────────────────┐   │
│  │ Routes & Endpoints                      │   │
│  │  - GET /api/v1/vehicles                │   │
│  │  - POST /api/v1/vehicles               │   │
│  │  - PUT /api/v1/vehicles/{id}           │   │
│  │  - DELETE /api/v1/vehicles/{id}        │   │
│  │  - GET /health                         │   │
│  └─────────────────────────────────────────┘   │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│     VALIDATION & SERIALIZATION LAYER            │
│  ┌─────────────────────────────────────────┐   │
│  │ Pydantic Models                         │   │
│  │  - VehicleCreate                        │   │
│  │  - VehicleUpdate                        │   │
│  │  - VehicleResponse                      │   │
│  │  - Custom Validators (VIN, placa)      │   │
│  └─────────────────────────────────────────┘   │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│        APPLICATION LOGIC LAYER                  │
│  (Future: Services, Business Logic)             │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│     DATABASE ACCESS LAYER (PyMongo)             │
│  ┌─────────────────────────────────────────┐   │
│  │ Database Connection Management          │   │
│  │  - MongoDB connection pool              │   │
│  │  - Index creation & management          │   │
│  │  - Query execution                      │   │
│  └─────────────────────────────────────────┘   │
└──────────────────┬──────────────────────────────┘
                   │ MongoDB Wire Protocol
                   ▼
┌─────────────────────────────────────────────────┐
│         MONGODB DATABASE                        │
│  ┌─────────────────────────────────────────┐   │
│  │ Collections:                            │   │
│  │  - vehicles                             │   │
│  │  - maintenance_records (future)         │   │
│  │  - drivers (future)                     │   │
│  │  - assignments (future)                 │   │
│  └─────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

---

## Request/Response Flow

```
┌──────────────────────────────────────────────────────────┐
│ CLIENT REQUEST                                           │
│ GET /api/v1/vehicles?limit=20&skip=0                    │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ FASTAPI ROUTER                                           │
│ vehicles.py - list_vehicles()                           │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ PYDANTIC VALIDATION                                      │
│ Query parameter validation                              │
│ - limit: int (1-100)                                    │
│ - skip: int (≥0)                                        │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ DATABASE QUERY                                           │
│ connection.py - get_database()                          │
│ collection.find(filter).skip(skip).limit(limit)         │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ MONGODB RESULT                                           │
│ Array of vehicle documents                              │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ RESPONSE FORMATTING                                      │
│ {                                                        │
│   "success": true,                                      │
│   "data": [...],                                        │
│   "pagination": {...},                                  │
│   "meta": {...}                                         │
│ }                                                        │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│ HTTP RESPONSE (200 OK)                                   │
│ Content-Type: application/json                          │
└──────────────────────────────────────────────────────────┘
```

---

## Component Interaction Diagram

```
┌─────────────────┐
│   config.py     │◄──────────────────────┐
│ (Settings &     │                       │
│  Config)        │                       │
└────────┬────────┘                       │
         │                                │
         ▼                                │
┌─────────────────────────────────────┐  │
│      main.py (FastAPI App)          │  │ imports
│  ┌──────────────────────────────┐   │  │
│  │ - CORS Middleware            │   │  │
│  │ - Request ID Middleware      │   │  │
│  │ - Router Registration        │   │  │
│  │ - Startup/Shutdown Events    │   │  │
│  └──────────────────────────────┘   │  │
└──────────┬──────────────────────────┘  │
           │                             │
      ┌────┴──────────────────┐          │
      │                       │          │
      ▼                       ▼          │
┌─────────────────┐   ┌─────────────────────┐
│ routes/         │   │ schemas/vehicle.py  │
│ vehicles.py     │   │ (Pydantic Models)   │
│ (Endpoints)     │   └─────────────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ database/connection.py              │
│ (MongoDB Connection & Indexes)      │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ MongoDB Instance                    │
│ - vehicles collection               │
│ - indexes                           │
│ - documents                         │
└─────────────────────────────────────┘
```

---

## Data Model Relationships

```
┌─────────────────────────────────────────────────────────┐
│ MONGODB COLLECTIONS                                     │
│                                                         │
│ ┌──────────────────────────────────────────────────┐   │
│ │ vehicles                                         │   │
│ │ ┌────────────────────────────────────────────┐   │   │
│ │ │ _id: ObjectId                              │   │   │
│ │ │ placa: String (unique)                     │   │   │
│ │ │ numero_economico: String (unique)          │   │   │
│ │ │ marca: String                              │   │   │
│ │ │ modelo: String                             │   │   │
│ │ │ anno: Integer                              │   │   │
│ │ │ tipo_vehiculo: Enum                        │   │   │
│ │ │ capacidad_carga_kg: Float                  │   │   │
│ │ │ numero_serie: String (unique, VIN)         │   │   │
│ │ │ estado_vehiculo: Enum                      │   │   │
│ │ │ fecha_alta: Date                           │   │   │
│ │ │ ultima_verificacion: Date                  │   │   │
│ │ │ poliza_seguro: String                      │   │   │
│ │ │ vigencia_seguro: Date                      │   │   │
│ │ │ [Optional Fields]                          │   │   │
│ │ │ createdAt: DateTime                        │   │   │
│ │ │ updatedAt: DateTime                        │   │   │
│ │ └────────────────────────────────────────────┘   │   │
│ └──────────────────────────────────────────────────┘   │
│                                                         │
│ (Future Collections)                                   │
│ ┌──────────────────────────────────────────────────┐   │
│ │ maintenance_records                              │   │
│ │ drivers                                          │   │
│ │ assignments                                      │   │
│ └──────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

---

## API Endpoints Mapping

```
┌─────────────────────────────────────────────────┐
│ GET /api/v1/vehicles                           │
│ ├─ Route: routes/vehicles.py:list_vehicles()  │
│ ├─ Validation: PaginationParams                │
│ ├─ Response: VehicleListResponse               │
│ └─ Database: vehicles.find() + skip + limit   │
├─────────────────────────────────────────────────┤
│ GET /api/v1/vehicles/{id}                      │
│ ├─ Route: routes/vehicles.py:get_vehicle()    │
│ ├─ Validation: ObjectId format                 │
│ ├─ Response: VehicleResponse                   │
│ └─ Database: vehicles.find_one({"_id": id})   │
├─────────────────────────────────────────────────┤
│ POST /api/v1/vehicles                          │
│ ├─ Route: routes/vehicles.py:create_vehicle() │
│ ├─ Validation: VehicleCreate schema            │
│ ├─ Response: VehicleResponse                   │
│ └─ Database: vehicles.insert_one({...})        │
├─────────────────────────────────────────────────┤
│ PUT /api/v1/vehicles/{id}                      │
│ ├─ Route: routes/vehicles.py:update_vehicle() │
│ ├─ Validation: VehicleUpdate schema            │
│ ├─ Response: VehicleResponse                   │
│ └─ Database: vehicles.update_one({...})        │
├─────────────────────────────────────────────────┤
│ DELETE /api/v1/vehicles/{id}                   │
│ ├─ Route: routes/vehicles.py:delete_vehicle() │
│ ├─ Validation: ObjectId format                 │
│ ├─ Response: 204 No Content                    │
│ └─ Database: vehicles.delete_one({...})        │
├─────────────────────────────────────────────────┤
│ GET /health                                    │
│ ├─ Route: routes/health.py:health_check()    │
│ ├─ Response: HealthResponse                    │
│ └─ Database: PING command                      │
└─────────────────────────────────────────────────┘
```

---

## Testing Architecture

```
┌───────────────────────────────────────────────────┐
│ Tests (pytest)                                    │
│                                                   │
│ ┌─────────────────────────────────────────────┐   │
│ │ conftest.py (Fixtures & Configuration)      │   │
│ │  - mock_mongodb                             │   │
│ │  - client (TestClient)                      │   │
│ │  - sample_vehicle                           │   │
│ │  - autouse_mock_db                          │   │
│ └─────────────────────────────────────────────┘   │
│                                                   │
│ ┌─────────────────────────────────────────────┐   │
│ │ test_vehicles.py                            │   │
│ │                                             │   │
│ │ TestHealthEndpoint (1 test)                 │   │
│ │ TestVehicleListEndpoint (4 tests)           │   │
│ │ TestVehicleGetEndpoint (3 tests)            │   │
│ │ TestVehicleCreateEndpoint (3 tests)         │   │
│ │ TestVehicleUpdateEndpoint (3 tests)         │   │
│ │ TestVehicleDeleteEndpoint (2 tests)         │   │
│ │                                             │   │
│ │ Total: 40+ test cases                       │   │
│ │ Coverage: ≥80% target                       │   │
│ └─────────────────────────────────────────────┘   │
│                                                   │
│ ┌─────────────────────────────────────────────┐   │
│ │ Mock Database (mongomock)                   │   │
│ │  - No real MongoDB needed for tests         │   │
│ │  - Fast execution                           │   │
│ │  - Isolated test environment                │   │
│ └─────────────────────────────────────────────┘   │
└───────────────────────────────────────────────────┘
```

---

## Docker Architecture

```
┌──────────────────────────────────────────────────┐
│ docker-compose.yaml                              │
│                                                  │
│ ┌────────────────────────────────────────────┐   │
│ │ mongodb Service                            │   │
│ │  - Image: mongo:7.0                        │   │
│ │  - Port: 27017                             │   │
│ │  - Volume: mongodb_data:/data/db          │   │
│ │  - Network: fleet-network                  │   │
│ │  - Health Check: mongosh ping             │   │
│ └────────────────────────────────────────────┘   │
│                                                  │
│ ┌────────────────────────────────────────────┐   │
│ │ api Service                                │   │
│ │  - Build: ./Dockerfile                     │   │
│ │  - Port: 8000                              │   │
│ │  - Depends on: mongodb (healthy)           │   │
│ │  - Environment: MongoDB connection string  │   │
│ │  - Volume: .:/app (for reload)            │   │
│ │  - Network: fleet-network                  │   │
│ │  - Health Check: /health endpoint          │   │
│ └────────────────────────────────────────────┘   │
│                                                  │
│ ┌────────────────────────────────────────────┐   │
│ │ Volumes                                    │   │
│ │  - mongodb_data (persistent)               │   │
│ └────────────────────────────────────────────┘   │
│                                                  │
│ ┌────────────────────────────────────────────┐   │
│ │ Networks                                   │   │
│ │  - fleet-network (bridge)                  │   │
│ └────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────┘
```

---

## Middleware & Processing Chain

```
HTTP Request
    ▼
┌───────────────────────────────┐
│ FastAPI Middleware Stack      │
├───────────────────────────────┤
│ 1. Request ID Middleware      │
│    ├─ Generates request_id   │
│    └─ Adds to response headers
├───────────────────────────────┤
│ 2. CORS Middleware            │
│    ├─ Validates origin        │
│    └─ Adds CORS headers       │
├───────────────────────────────┤
│ 3. Built-in Error Handling    │
│    ├─ HTTPException handling  │
│    └─ 422 validation errors   │
└───────────────────────────────┘
    ▼
Route Handler
    ▼
Pydantic Validation
    ▼
Business Logic
    ▼
Database Operation
    ▼
Response Formatting
    ▼
HTTP Response
```

---

## Data Validation Pipeline

```
Input Data
    ▼
┌─────────────────────────────────┐
│ FastAPI Automatic Validation    │
│  - Query parameters             │
│  - Path parameters              │
│  - Request body                 │
└──────────┬──────────────────────┘
           ▼
┌─────────────────────────────────┐
│ Pydantic Model Validation       │
│  - Field types                  │
│  - Field constraints            │
│  - Custom validators            │
│  - Enums                        │
└──────────┬──────────────────────┘
           ▼
┌─────────────────────────────────┐
│ Custom Validators               │
│  - VIN format (17 chars)        │
│  - License plate format         │
│  - Date range validation        │
│  - Enum validation              │
└──────────┬──────────────────────┘
           ▼
┌─────────────────────────────────┐
│ Database Constraints            │
│  - Unique indexes               │
│  - ObjectId validation          │
└──────────┬──────────────────────┘
           ▼
Valid Data Ready for Processing
```

---

## File Dependencies

```
src/main.py
├── imports config.py
├── imports database/connection.py
│   ├── uses pymongo
│   └── implements get_database()
├── imports routes/vehicles.py
│   ├── uses get_database()
│   └── uses schemas/vehicle.py
├── imports routes/health.py
│   └── uses get_database()
└── imports schemas/vehicle.py
    ├── uses Pydantic
    ├── defines VehicleBase
    ├── defines VehicleCreate
    ├── defines VehicleUpdate
    └── defines VehicleResponse
```

---

## Deployment Flow

```
Developer Code
    ▼
Git Push
    ▼
Docker Build
    ├─ Build image
    └─ Tag image
    ▼
Docker Compose Up
    ├─ Start MongoDB
    ├─ Start API
    ├─ Create network
    └─ Create volumes
    ▼
Health Checks
    ├─ MongoDB ping
    └─ API /health endpoint
    ▼
Ready for Production
```

---

This architecture ensures:
- ✅ **Separation of Concerns**: Each component has a clear responsibility
- ✅ **Scalability**: Easy to add new collections and endpoints
- ✅ **Testability**: Mockable dependencies for unit testing
- ✅ **Maintainability**: Clear structure and documentation
- ✅ **Production-Ready**: Docker containerization and health checks
