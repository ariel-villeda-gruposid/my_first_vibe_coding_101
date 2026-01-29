# Fleet Management API

RESTful API for managing a Mexican truck transportation company's vehicle fleet. Built with FastAPI, MongoDB, and PyMongo.

## Overview

This API provides comprehensive endpoints for managing vehicles in a fleet management system. It implements RESTful principles with proper HTTP methods, status codes, pagination, and filtering capabilities.

### Features

- ✅ RESTful API with FastAPI
- ✅ MongoDB integration with PyMongo
- ✅ Pydantic data validation
- ✅ Automatic OpenAPI/Swagger documentation
- ✅ Docker & Docker Compose support
- ✅ Comprehensive pytest test suite
- ✅ Request/Response standardization
- ✅ Error handling and validation
- ✅ MongoDB indexes for performance
- ✅ Health check endpoint

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.11+ |
| Web Framework | FastAPI |
| Database | MongoDB |
| ODM/Driver | PyMongo |
| Testing | pytest + pytest-cov |
| Containerization | Docker & Docker Compose |
| API Documentation | OpenAPI 3.0 / Swagger UI |

## Project Structure

```
assigment_1/
├── src/
│   ├── __init__.py
│   ├── main.py                      # FastAPI app entry point
│   ├── config.py                    # Configuration
│   ├── database/
│   │   ├── __init__.py
│   │   └── connection.py            # MongoDB connection
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── vehicles.py              # Vehicle endpoints
│   │   └── health.py                # Health check
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── vehicle.py               # Pydantic schemas
│   ├── models/                      # (Future) Business logic
│   └── utils/                       # (Future) Utilities
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fixtures
│   └── test_vehicles.py             # Vehicle endpoint tests
├── docker-compose.yaml              # Docker Compose configuration
├── Dockerfile                       # Docker image definition
├── requirements.txt                 # Python dependencies
├── .env.example                     # Example environment variables
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

## API Endpoints

### Vehicles Collection

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/vehicles` | List all vehicles with pagination |
| GET | `/api/v1/vehicles/{id}` | Get a single vehicle by ID |
| POST | `/api/v1/vehicles` | Create a new vehicle |
| PUT | `/api/v1/vehicles/{id}` | Update an existing vehicle |
| DELETE | `/api/v1/vehicles/{id}` | Delete a vehicle |

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |
| GET | `/` | API information |
| GET | `/docs` | Swagger UI documentation |
| GET | `/redoc` | ReDoc documentation |

## Getting Started

### Prerequisites

- Python 3.11 or higher
- MongoDB 5.0 or higher (local instance or Docker)
- Docker & Docker Compose (optional, for containerized deployment)

### Installation

1. **Clone the repository**
   ```bash
   cd assigment_1
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   
   Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your MongoDB configuration:
   ```
   MONGODB_URL=mongodb://localhost:27017/fleet_management
   DATABASE_NAME=fleet_management
   ```

### Running Locally

#### Option 1: With Docker Compose (Recommended)

```bash
docker-compose up -d
```

The API will be available at `http://localhost:8000`

#### Option 2: Manual Setup

1. **Start MongoDB**
   ```bash
   # If installed locally
   mongod
   
   # Or with Docker
   docker run -d -p 27017:27017 mongo:7.0
   ```

2. **Run the API**
   ```bash
   python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Accessing the API

- **API Base URL**: `http://localhost:8000/api/v1`
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **Health Check**: `http://localhost:8000/health`

## API Usage Examples

### Create a Vehicle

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

### List Vehicles with Pagination

```bash
curl "http://localhost:8000/api/v1/vehicles?limit=10&skip=0"
```

### Get a Single Vehicle

```bash
curl "http://localhost:8000/api/v1/vehicles/{vehicle_id}"
```

### Update a Vehicle

```bash
curl -X PUT "http://localhost:8000/api/v1/vehicles/{vehicle_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "kilometraje_actual": 150000,
    "estado_vehiculo": "IN_MAINTENANCE"
  }'
```

### Delete a Vehicle

```bash
curl -X DELETE "http://localhost:8000/api/v1/vehicles/{vehicle_id}"
```

### Health Check

```bash
curl "http://localhost:8000/health"
```

## Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_vehicles.py

# Run with verbose output
pytest -v
```

### Test Coverage

```bash
pytest --cov=src --cov-report=term-missing
```

View coverage report in `htmlcov/index.html`

## Data Model

### Vehicle Document

```json
{
  "_id": "507f1f77bcf86cd799439011",
  "placa": "ABC-1234",
  "numero_economico": "FLT-0001",
  "marca": "Kenworth",
  "modelo": "T680",
  "anno": 2022,
  "tipo_vehiculo": "TRACTOR_TRUCK",
  "capacidad_carga_kg": 25000.0,
  "numero_serie": "1XKWDB0X97J156743",
  "estado_vehiculo": "ACTIVE",
  "fecha_alta": "2022-03-15",
  "ultima_verificacion": "2025-12-20",
  "poliza_seguro": "POL-2025-001234",
  "vigencia_seguro": "2026-12-31",
  "kilometraje_actual": 125000,
  "tipo_combustible": "DIESEL",
  "rendimiento_km_litro": 5.5,
  "gps_id": "GPS-001",
  "base_operativa": "CDMX Central",
  "createdAt": "2022-03-15T10:00:00Z",
  "updatedAt": "2025-01-28T15:00:00Z"
}
```

### Field Descriptions

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| placa | string | ✓ | Mexican license plate (unique) |
| numero_economico | string | ✓ | Internal fleet number (unique) |
| marca | string | ✓ | Vehicle brand |
| modelo | string | ✓ | Vehicle model |
| anno | integer | ✓ | Year of manufacture (1990-current) |
| tipo_vehiculo | enum | ✓ | Type: TRACTOR_TRUCK, RIGID_TRUCK, TRAILER, DOLLY |
| capacidad_carga_kg | float | ✓ | Load capacity in kilograms |
| numero_serie | string | ✓ | VIN (17 characters, unique) |
| estado_vehiculo | enum | ✓ | Status: ACTIVE, IN_MAINTENANCE, OUT_OF_SERVICE |
| fecha_alta | date | ✓ | Date added to fleet |
| ultima_verificacion | date | ✓ | Last inspection date |
| poliza_seguro | string | ✓ | Insurance policy number |
| vigencia_seguro | date | ✓ | Insurance expiration date |
| kilometraje_actual | integer | ✗ | Current odometer reading |
| tipo_combustible | enum | ✗ | Fuel type: DIESEL, NATURAL_GAS, ELECTRIC |
| rendimiento_km_litro | float | ✗ | Fuel efficiency |
| gps_id | string | ✗ | GPS tracker identifier |
| base_operativa | string | ✗ | Home base/terminal location |

## Response Format

### Success Response

```json
{
  "success": true,
  "data": { /* Entity data */ },
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz123"
  }
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {}
  },
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz123"
  }
}
```

### List Response with Pagination

```json
{
  "success": true,
  "data": [ /* Array of vehicles */ ],
  "pagination": {
    "total": 100,
    "limit": 20,
    "skip": 0,
    "has_more": true
  },
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz123"
  }
}
```

## HTTP Status Codes

- `200 OK` - Successful GET, PUT, PATCH
- `201 Created` - Successful POST
- `204 No Content` - Successful DELETE
- `400 Bad Request` - Invalid input
- `404 Not Found` - Resource not found
- `409 Conflict` - Duplicate key error
- `422 Unprocessable Entity` - Validation error
- `500 Internal Server Error` - Server error

## Pagination

List endpoints support pagination using `limit` and `skip` query parameters:

```
GET /api/v1/vehicles?limit=20&skip=0
```

- `limit`: Number of items per page (default: 20, max: 100)
- `skip`: Number of items to skip (default: 0)

## Filtering

List endpoints support filtering:

```
GET /api/v1/vehicles?estado_vehiculo=ACTIVE&tipo_vehiculo=TRACTOR_TRUCK
```

## Sorting

Results are sorted by creation date in descending order by default.

## Database Indexes

The API automatically creates the following indexes:

- `vehicles.placa` (unique)
- `vehicles.numero_economico` (unique)
- `vehicles.numero_serie` (unique)
- `vehicles.estado_vehiculo`
- `vehicles.tipo_vehiculo`
- `vehicles.vigencia_seguro`
- `vehicles.createdAt` (descending)

## Docker Commands

### Build Image

```bash
docker build -t fleet-api:latest .
```

### Start Services

```bash
docker-compose up -d
```

### Stop Services

```bash
docker-compose down
```

### View Logs

```bash
docker-compose logs -f api
```

### Access Database

```bash
docker-compose exec mongodb mongosh -u admin -p password --authenticationDatabase admin
```

## Development

### Code Quality

```bash
# Format code
black src/ tests/

# Linting
flake8 src/ tests/

# Type checking
mypy src/

# Sort imports
isort src/ tests/
```

### Running in Debug Mode

Set `DEBUG=true` in `.env` and restart the API:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Troubleshooting

### MongoDB Connection Issues

1. Verify MongoDB is running
2. Check connection string in `.env`
3. Ensure MongoDB credentials are correct
4. Check firewall settings (port 27017)

### Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Test Failures

```bash
# Clear pytest cache
pytest --cache-clear

# Run with verbose output
pytest -v -s
```

## Performance

- Pagination: Prevents large data transfers
- Indexes: Database queries optimized
- Filtering: Server-side filtering reduces bandwidth
- Connection pooling: MongoDB driver pooling enabled by default

## Security Notes

- Change default MongoDB credentials in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement authentication/authorization (JWT, OAuth2, etc.)
- Validate all inputs on both client and server

## Future Enhancements

- [ ] Authentication & Authorization (JWT)
- [ ] Role-based access control
- [ ] Maintenance records endpoints
- [ ] Driver management endpoints
- [ ] Vehicle assignment endpoints
- [ ] Advanced filtering and search
- [ ] Caching layer (Redis)
- [ ] Rate limiting
- [ ] API versioning strategy
- [ ] GraphQL support
- [ ] WebSocket real-time updates

## Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Ensure tests pass: `pytest`
5. Format code: `black src/`
6. Submit pull request

## License

This project is licensed under the Apache 2.0 License.

## Contact

For questions or issues, please create an issue in the repository.

## Changelog

### v1.0.0 (2026-01-28)

- Initial API release
- Vehicle CRUD endpoints
- MongoDB integration
- Comprehensive test suite
- Docker support
- OpenAPI documentation
