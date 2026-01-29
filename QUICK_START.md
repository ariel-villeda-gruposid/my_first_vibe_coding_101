# Quick Reference Guide

## 🚀 Get Started in 5 Minutes

### With Docker Compose (No setup needed!)

```bash
# Start everything
docker-compose up -d

# Visit the API
# Swagger UI: http://localhost:8000/docs
# ReDoc: http://localhost:8000/redoc
# Health: http://localhost:8000/health
```

### Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment config
cp .env.example .env

# 5. Start MongoDB (Docker)
docker run -d -p 27017:27017 mongo:7.0

# 6. Run the API
python -m uvicorn src.main:app --reload
```

---

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api/v1
```

### Vehicles Endpoints

#### List Vehicles
```bash
curl "http://localhost:8000/api/v1/vehicles"
```

**Query Parameters:**
- `limit=20` - Items per page
- `skip=0` - Items to skip
- `estado_vehiculo=ACTIVE` - Filter by status
- `tipo_vehiculo=TRACTOR_TRUCK` - Filter by type

#### Get Vehicle
```bash
curl "http://localhost:8000/api/v1/vehicles/{id}"
```

#### Create Vehicle
```bash
curl -X POST "http://localhost:8000/api/v1/vehicles" \
  -H "Content-Type: application/json" \
  -d '{
    "placa": "ABC-1234",
    "numero_economico": "FLT-0001",
    "marca": "Kenworth",
    "modelo": "T680",
    "anno": 2022,
    "tipo_vehiculo": "TRACTOR_TRUCK",
    "capacidad_carga_kg": 25000,
    "numero_serie": "1XKWDB0X97J156743",
    "fecha_alta": "2022-03-15",
    "ultima_verificacion": "2025-12-20",
    "poliza_seguro": "POL-2025-001234",
    "vigencia_seguro": "2026-12-31"
  }'
```

#### Update Vehicle
```bash
curl -X PUT "http://localhost:8000/api/v1/vehicles/{id}" \
  -H "Content-Type: application/json" \
  -d '{
    "kilometraje_actual": 150000,
    "estado_vehiculo": "IN_MAINTENANCE"
  }'
```

#### Delete Vehicle
```bash
curl -X DELETE "http://localhost:8000/api/v1/vehicles/{id}"
```

### System Endpoints

#### Health Check
```bash
curl "http://localhost:8000/health"
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "database": "connected",
  "timestamp": "2026-01-28T10:30:00Z"
}
```

---

## 🧪 Testing

### Run All Tests
```bash
pytest
```

### Run with Coverage
```bash
pytest --cov=src --cov-report=html
```

### Run Specific Test File
```bash
pytest tests/test_vehicles.py -v
```

### Run Specific Test
```bash
pytest tests/test_vehicles.py::TestVehicleCreateEndpoint::test_create_vehicle_success -v
```

---

## 🐳 Docker Commands

### Start All Services
```bash
docker-compose up -d
```

### Stop All Services
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f api
```

### Rebuild Image
```bash
docker-compose build --no-cache
docker-compose up -d
```

### Access MongoDB Shell
```bash
docker-compose exec mongodb mongosh -u admin -p password --authenticationDatabase admin
```

---

## 📊 Vehicle Status Values

```
ACTIVE              - Vehicle is operational
IN_MAINTENANCE      - Under maintenance
OUT_OF_SERVICE      - Temporarily unavailable
```

## 🚚 Vehicle Type Values

```
TRACTOR_TRUCK       - Powered tractor unit
RIGID_TRUCK         - Single rigid unit
TRAILER             - Unpowered trailer
DOLLY               - Converter/dolly
```

## ⛽ Fuel Type Values

```
DIESEL              - Standard diesel
NATURAL_GAS         - Compressed/liquefied gas
ELECTRIC            - Electric/battery
```

---

## 📝 Response Format

### Success (200/201)
```json
{
  "success": true,
  "data": { /* entity */ },
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz"
  }
}
```

### Error (400/404/etc)
```json
{
  "success": false,
  "error": {
    "detail": "Error message"
  },
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz"
  }
}
```

### List (200)
```json
{
  "success": true,
  "data": [ /* array */ ],
  "pagination": {
    "total": 100,
    "limit": 20,
    "skip": 0,
    "has_more": true
  },
  "meta": { }
}
```

---

## 🔧 Common Tasks

### Create Sample Data
```python
# Use Python script or MongoDB directly
# See tests/conftest.py for sample vehicle structure
```

### Reset Database
```bash
docker-compose down -v
docker-compose up -d
```

### Check API Health
```bash
curl "http://localhost:8000/health"
```

### Access Swagger UI
```
http://localhost:8000/docs
```

### Access ReDoc
```
http://localhost:8000/redoc
```

---

## 📚 Key Files

| File | Purpose |
|------|---------|
| `src/main.py` | FastAPI application |
| `src/routes/vehicles.py` | Vehicle endpoints |
| `src/schemas/vehicle.py` | Data validation |
| `src/database/connection.py` | MongoDB connection |
| `tests/test_vehicles.py` | Tests |
| `docker-compose.yaml` | Local environment |
| `README.md` | Complete documentation |
| `.env.example` | Configuration template |

---

## 🆘 Troubleshooting

### MongoDB Connection Error
```bash
# Check if MongoDB is running
docker ps | grep mongodb

# Or start it
docker run -d -p 27017:27017 mongo:7.0
```

### Port Already in Use
```bash
# Change port in docker-compose.yaml or .env
# Or kill process using port
# Windows: netstat -ano | findstr :8000
# Linux: lsof -i :8000
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Tests Failing
```bash
# Clear cache and run again
pytest --cache-clear -v
```

---

## 📖 Documentation Files

- **README.md** - Complete user guide
- **IMPLEMENTATION_SUMMARY.md** - What was built
- **specs/constitution.md** - Coding standards
- **specs/data_model.md** - Data schema
- **specs/spec.md** - API specification
- **specs/plan.md** - Development plan
- **specs/tasks.md** - Detailed tasks
- **contracts/openapi.yaml** - OpenAPI spec

---

## ✅ Validation Rules

### Vehicle Fields

| Field | Rules |
|-------|-------|
| placa | 5-10 chars, unique, uppercase |
| numero_economico | 1-20 chars, unique |
| numero_serie | Exactly 17 chars (VIN), unique |
| anno | 1990-2026 |
| capacidad_carga_kg | > 0 |
| estado_vehiculo | ACTIVE, IN_MAINTENANCE, OUT_OF_SERVICE |
| vigencia_seguro | Future date |

---

## 🔄 Workflow Example

1. **Start API**
   ```bash
   docker-compose up -d
   ```

2. **Create Vehicle**
   ```bash
   curl -X POST "http://localhost:8000/api/v1/vehicles" -d {...}
   ```

3. **List Vehicles**
   ```bash
   curl "http://localhost:8000/api/v1/vehicles"
   ```

4. **Get Vehicle**
   ```bash
   curl "http://localhost:8000/api/v1/vehicles/{id}"
   ```

5. **Update Vehicle**
   ```bash
   curl -X PUT "http://localhost:8000/api/v1/vehicles/{id}" -d {...}
   ```

6. **Delete Vehicle**
   ```bash
   curl -X DELETE "http://localhost:8000/api/v1/vehicles/{id}"
   ```

---

**For detailed information, see README.md or the specs directory.**
