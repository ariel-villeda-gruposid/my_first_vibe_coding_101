# Fleet Management API - Specification

## Project Implementation Status
**Current Date**: January 28, 2026  
**Overall Progress**: 18/30 tasks completed (60%)  
**Status**: 🚀 Core API endpoints working - ready for additional endpoint development

## Overview
RESTful API for managing a Mexican truck transportation company's vehicle fleet. The API provides comprehensive endpoints for managing vehicles, maintenance records, drivers, and vehicle assignments using MongoDB as the primary data store.

**Technology Stack**: FastAPI + MongoDB + Pydantic v2

## API Base Information
- **API Version**: 1.0.0
- **Base URL**: `http://localhost:8000/api/v1`
- **Documentation**: Swagger UI at `/docs`, ReDoc at `/redoc`
- **Content-Type**: `application/json`
- **Authentication**: Bearer Token (JWT) - *Future implementation*
- **Response Format**: JSON
- **Database**: MongoDB 7.0
- **Server**: Uvicorn (FastAPI ASGI)

## API Principles
1. **RESTful Design**: Follow REST conventions with proper HTTP methods and status codes
2. **Pagination**: Large collections support `limit` and `skip` query parameters (MongoDB style)
3. **Filtering**: Resources support filtering via query parameters (status, type, etc.)
4. **Sorting**: Default sort by creation date (createdAt) descending
5. **Error Handling**: Standardized error response format with error codes
6. **Date Format**: All dates use ISO 8601 format (YYYY-MM-DD for date fields)
7. **ObjectId Format**: MongoDB ObjectId represented as string in JSON responses
8. **Type Validation**: Pydantic v2 schema validation on all requests

## Standard Response Format

### Success Response (2xx)
```json
{
  "success": true,
  "data": {},
  "meta": {
    "timestamp": "2026-01-28T10:30:00Z",
    "request_id": "req_xyz123"
  }
}
```

### Error Response (4xx, 5xx)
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

## Pagination Response Format
```json
{
  "success": true,
  "data": [],
  "pagination": {
    "total": 100,
    "limit": 10,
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
- `200 OK`: Successful GET, PUT, PATCH
- `201 Created`: Successful POST
- `204 No Content`: Successful DELETE
- `400 Bad Request`: Invalid input or validation error
- `401 Unauthorized`: Missing or invalid authentication
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict (duplicate, etc.)
- `422 Unprocessable Entity`: Validation error details provided
- `500 Internal Server Error`: Server error
- `503 Service Unavailable`: Service temporarily unavailable

## Vehicle Endpoints

### ✅ IMPLEMENTED Endpoints

#### Health Check (System)
- **Endpoint**: `GET /health`
- **Description**: Check API health status
- **Status**: ✅ IMPLEMENTED
- **Response**: 200 with health status and timestamp

#### List Vehicles
- **Endpoint**: `GET /api/v1/vehicles`
- **Description**: Retrieve all vehicles with optional filtering and pagination
- **Status**: ✅ IMPLEMENTED
- **Query Parameters**:
  - `limit` (optional, default 20): Items per page
  - `skip` (optional, default 0): Pagination skip (MongoDB style)
  - `estado_vehiculo` (optional): Filter by status (ACTIVE, IN_MAINTENANCE, OUT_OF_SERVICE)
  - `tipo_vehiculo` (optional): Filter by type (TRACTOR_TRUCK, RIGID_TRUCK, TRAILER, DOLLY)
- **Response**: 200 with paginated list of vehicles
- **Error Codes**: 400, 500

#### Get Vehicle
- **Endpoint**: `GET /api/v1/vehicles/{vehicle_id}`
- **Description**: Retrieve details of a specific vehicle by MongoDB ObjectId
- **Status**: ✅ IMPLEMENTED
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Response**: 200 with vehicle object
- **Error Codes**: 404, 500

#### Create Vehicle
- **Endpoint**: `POST /api/v1/vehicles`
- **Description**: Add a new vehicle to the fleet
- **Status**: ✅ IMPLEMENTED (with date serialization fix)
- **Request Body**:
  - `placa` (required, string, unique): Mexican license plate
  - `numero_economico` (required, string, unique): Internal fleet number
  - `marca` (required, string): Vehicle brand
  - `modelo` (required, string): Vehicle model
  - `anno` (required, integer, 1990-current): Manufacturing year
  - `tipo_vehiculo` (required, enum): Vehicle type
  - `capacidad_carga_kg` (required, float > 0): Load capacity in kg
  - `numero_serie` (required, string, unique): VIN
  - `fecha_alta` (required, date ISO): Date added to fleet
  - `ultima_verificacion` (required, date ISO): Last inspection date
  - `poliza_seguro` (required, string): Insurance policy number
  - `vigencia_seguro` (required, date ISO, future): Insurance expiration
  - `kilometraje_actual` (optional, integer ≥ 0): Current odometer reading
  - `tipo_combustible` (optional, enum): Fuel type
  - `rendimiento_km_litro` (optional, float > 0): Fuel efficiency
  - `gps_id` (optional, string): GPS tracker identifier
  - `base_operativa` (optional, string): Home base location
  - `estado_vehiculo` (optional, default: ACTIVE): Vehicle status
- **Response**: 201 with created vehicle object including generated ObjectId
- **Error Codes**: 400, 422, 500

#### Update Vehicle
- **Endpoint**: `PUT /api/v1/vehicles/{vehicle_id}`
- **Description**: Update a vehicle's information
- **Status**: ✅ IMPLEMENTED
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Request Body**: Any vehicle fields (partial update supported)
- **Response**: 200 with updated vehicle object
- **Error Codes**: 400, 404, 422, 500

#### Delete Vehicle
- **Endpoint**: `DELETE /api/v1/vehicles/{vehicle_id}`
- **Description**: Remove a vehicle from the fleet
- **Status**: ✅ IMPLEMENTED
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Response**: 204 No Content
- **Error Codes**: 404, 500

### ⏳ PENDING Endpoints

#### Update Vehicle Status
- **Endpoint**: `PATCH /api/v1/vehicles/{vehicle_id}/status`
- **Description**: Change vehicle operational status
- **Status**: ⏳ PENDING
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Request Body**:
  - `estado_vehiculo` (required, enum: ACTIVE, IN_MAINTENANCE, OUT_OF_SERVICE)
- **Response**: 200 with updated vehicle object
- **Error Codes**: 400, 404, 500

## Maintenance Record Endpoints (⏳ PENDING)

### List Maintenance Records
- **Endpoint**: `GET /api/v1/vehicles/{vehicle_id}/maintenance`
- **Description**: Get maintenance history for a specific vehicle
- **Status**: ⏳ PENDING
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Query Parameters**:
  - `limit` (optional, default 20)
  - `skip` (optional, default 0)
- **Response**: 200 with paginated maintenance records
- **Error Codes**: 404, 500

### Get Maintenance Record
- **Endpoint**: `GET /api/v1/maintenance/{maintenance_id}`
- **Description**: Retrieve details of a specific maintenance record
- **Status**: ⏳ PENDING
- **Path Parameters**: `maintenance_id` (MongoDB ObjectId as string)
- **Response**: 200 with maintenance record
- **Error Codes**: 404, 500

### Create Maintenance Record
- **Endpoint**: `POST /api/v1/vehicles/{vehicle_id}/maintenance`
- **Description**: Add a new maintenance record for a vehicle
- **Status**: ⏳ PENDING
- **Path Parameters**: `vehicle_id` (MongoDB ObjectId as string)
- **Request Body**:
  - `tipo_mantenimiento` (required, enum): Type of maintenance
  - `descripcion` (required, string): Details of service
  - `kilometraje_servicio` (required, integer ≥ 0): Mileage at service
  - `fecha_servicio` (required, date ISO): Service date
  - `costo_mxn` (optional, decimal ≥ 0): Cost in MXN
  - `nombre_tecnico` (optional, string): Technician name
  - `piezas_reemplazadas` (optional, string): Replaced parts
  - `proxima_fecha_servicio` (optional, date ISO): Next service date
- **Response**: 201 with created maintenance record
- **Error Codes**: 400, 404, 422, 500

### Update Maintenance Record
- **Endpoint**: `PUT /api/v1/maintenance/{maintenance_id}`
- **Description**: Update a maintenance record
- **Status**: ⏳ PENDING
- **Path Parameters**: `maintenance_id` (MongoDB ObjectId as string)
- **Request Body**: Any maintenance fields
- **Response**: 200 with updated record
- **Error Codes**: 400, 404, 422, 500

### Delete Maintenance Record
- **Endpoint**: `DELETE /api/v1/maintenance/{maintenance_id}`
- **Description**: Remove a maintenance record
- **Status**: ⏳ PENDING
- **Path Parameters**: `maintenance_id` (MongoDB ObjectId as string)
- **Response**: 204 No Content
- **Error Codes**: 404, 500

## Driver Endpoints

### List Drivers
- **Endpoint**: `GET /conductores`
- **Description**: Retrieve all drivers with optional filtering
- **Query Parameters**:
  - `estado_conductor` (optional): Filter by status (ACTIVE, ON_LEAVE, SUSPENDED, INACTIVE)
  - `limit` (optional, default 20)
  - `skip` (optional, default 0)
  - `sort_by` (optional, default -createdAt)
- **Response**: 200 with paginated driver list
- **Error Codes**: 400, 500

### Get Driver
- **Endpoint**: `GET /conductores/{driver_id}`
- **Description**: Retrieve driver details
- **Path Parameters**: `driver_id` (MongoDB ObjectId)
- **Response**: 200 with driver object
- **Error Codes**: 404, 500

### Create Driver
- **Endpoint**: `POST /conductores`
- **Description**: Add a new driver to the system
- **Request Body**:
  - `nombre` (required, string): First name
  - `apellido` (required, string): Last name
  - `email` (required, email format): Email address
  - `telefono` (required, string): Phone number
  - `numero_licencia` (required, unique string): License number
  - `vigencia_licencia` (required, future date): License expiry
  - `fecha_contratacion` (required, date): Hire date
  - `anos_experiencia` (required, integer ≥ 0): Years of experience
  - `calificacion_seguridad` (optional, decimal 0-5): Safety rating
  - `notas` (optional, string): Additional notes
- **Response**: 201 with created driver
- **Error Codes**: 400, 422, 500

### Update Driver
- **Endpoint**: `PUT /conductores/{driver_id}`
- **Description**: Update driver information
- **Path Parameters**: `driver_id` (MongoDB ObjectId)
- **Request Body**: Any driver fields
- **Response**: 200 with updated driver
- **Error Codes**: 400, 404, 422, 500

### Update Driver Status
- **Endpoint**: `PATCH /conductores/{driver_id}/estado`
- **Description**: Change driver operational status
- **Path Parameters**: `driver_id` (MongoDB ObjectId)
- **Request Body**:
  - `estado_conductor` (required, enum: ACTIVE, ON_LEAVE, SUSPENDED, INACTIVE)
- **Response**: 200 with updated driver
- **Error Codes**: 400, 404, 500

### Delete Driver
- **Endpoint**: `DELETE /conductores/{driver_id}`
- **Description**: Remove a driver from the system
- **Path Parameters**: `driver_id` (MongoDB ObjectId)
- **Response**: 204 No Content
- **Error Codes**: 404, 500

## Vehicle Assignment Endpoints

### List Assignments
- **Endpoint**: `GET /asignaciones`
- **Description**: Retrieve all vehicle assignments
- **Query Parameters**:
  - `estado_asignacion` (optional): Filter by status (PENDING, ACTIVE, COMPLETED, CANCELLED)
  - `vehicle_id` (optional): Filter by vehicle
  - `driver_id` (optional): Filter by driver
  - `limit` (optional, default 20)
  - `skip` (optional, default 0)
- **Response**: 200 with paginated assignments
- **Error Codes**: 400, 500

### Get Assignment
- **Endpoint**: `GET /asignaciones/{assignment_id}`
- **Description**: Retrieve assignment details
- **Path Parameters**: `assignment_id` (MongoDB ObjectId)
- **Response**: 200 with assignment object
- **Error Codes**: 404, 500

### Create Assignment
- **Endpoint**: `POST /asignaciones`
- **Description**: Create a new driver-vehicle assignment
- **Request Body**:
  - `vehicle_id` (required, MongoDB ObjectId)
  - `driver_id` (required, MongoDB ObjectId)
  - `fecha_asignacion` (required, date)
  - `fecha_retorno_esperada` (optional, future date)
  - `nombre_ruta` (optional, string)
  - `distancia_km` (optional, decimal ≥ 0)
  - `notas` (optional, string)
- **Response**: 201 with created assignment
- **Error Codes**: 400, 422, 500

### Update Assignment
- **Endpoint**: `PUT /asignaciones/{assignment_id}`
- **Description**: Update an assignment
- **Path Parameters**: `assignment_id` (MongoDB ObjectId)
- **Request Body**: Any assignment fields
- **Response**: 200 with updated assignment
- **Error Codes**: 400, 404, 422, 500

### Complete Assignment
- **Endpoint**: `PATCH /asignaciones/{assignment_id}/completar`
- **Description**: Mark an assignment as completed
- **Path Parameters**: `assignment_id` (MongoDB ObjectId)
- **Request Body**:
  - `fecha_retorno_actual` (required, date)
- **Response**: 200 with updated assignment
- **Error Codes**: 400, 404, 500

### Delete Assignment
- **Endpoint**: `DELETE /asignaciones/{assignment_id}`
- **Description**: Cancel/remove an assignment
- **Path Parameters**: `assignment_id` (MongoDB ObjectId)
- **Response**: 204 No Content
- **Error Codes**: 404, 500

## Health Check Endpoint

### System Health
- **Endpoint**: `GET /health`
- **Description**: Check API health and database connectivity
- **Response**: 200 with health status
- **Response Format**:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "database": "connected",
  "timestamp": "2026-01-28T10:30:00Z"
}
```

## Error Codes Reference

| Code | HTTP Status | Description |
|------|-------------|-------------|
| VALIDATION_ERROR | 422 | Input validation failed |
| RESOURCE_NOT_FOUND | 404 | Requested resource does not exist |
| RESOURCE_CONFLICT | 409 | Resource conflict (duplicate, etc.) |
| UNAUTHORIZED | 401 | Missing or invalid authentication |
| FORBIDDEN | 403 | Insufficient permissions |
| INVALID_REQUEST | 400 | Malformed request |
| SERVER_ERROR | 500 | Internal server error |
| SERVICE_UNAVAILABLE | 503 | Service temporarily unavailable |

## Rate Limiting
- **Limit**: 1000 requests per hour per IP
- **Headers**: 
  - `X-RateLimit-Limit`: Total requests allowed
  - `X-RateLimit-Remaining`: Requests remaining
  - `X-RateLimit-Reset`: Unix timestamp when limit resets

## Changelog
- **v1.0.0** (2026-01-28): Initial API specification
