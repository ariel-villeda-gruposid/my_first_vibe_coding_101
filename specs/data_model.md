# Fleet Management System - Data Model

## Overview
This document defines the core data entities for the Mexican truck transportation company's vehicle fleet management system. The system uses MongoDB for flexible document storage.

## Core Entities

### Vehicle (vehicles collection)
The primary entity representing a truck in the company's fleet.

#### A) Required Attributes

**Fields:**
- `_id` (ObjectId): MongoDB auto-generated unique identifier
- `placa` (String, Unique, Not Null): Mexican license plate (format validation required)
  - Example: "ABC-1234" or "ABC1234"
  - Must be unique in the fleet
- `numero_economico` (String, Unique, Not Null): Internal fleet number
  - Example: "FLT-0001", "V-001"
  - Used for internal identification and tracking
- `marca` (String, Not Null): Vehicle brand/manufacturer
  - Examples: "Kenworth", "Freightliner", "International", "Volvo", "Scania"
- `modelo` (String, Not Null): Vehicle model
  - Example: "T680", "114SD", "7400"
- `anno` (Integer, Not Null): Year of manufacture
  - Range: 1990 to current year
  - Must be valid manufacturing year
- `tipo_vehiculo` (Enum, Not Null): Type of vehicle
  - `TRACTOR_TRUCK`: Powered tractor unit pulling trailers
  - `RIGID_TRUCK`: Single rigid unit (no trailer)
  - `TRAILER`: Unpowered trailer unit
  - `DOLLY`: Converter/dolly for double trailers
- `capacidad_carga_kg` (Float, Not Null): Load capacity in kilograms
  - Must be greater than 0
  - Typical range: 5000 - 30000 kg
- `numero_serie` (String, Unique, Not Null): Vehicle Identification Number (VIN)
  - 17-character standardized code
  - Must be unique across fleet
- `estado_vehiculo` (Enum, Not Null): Current operational status
  - `ACTIVE`: Vehicle is operational and available
  - `IN_MAINTENANCE`: Currently undergoing maintenance
  - `OUT_OF_SERVICE`: Temporarily unavailable (not operational)
  - Default: `ACTIVE`
- `fecha_alta` (DateTime, Not Null): Date vehicle was added to fleet
  - Typically the acquisition date or registration date
- `ultima_verificacion` (DateTime, Not Null): Last inspection/verification date
  - Last technical inspection or maintenance verification
  - Important for compliance tracking
- `poliza_seguro` (String, Not Null): Insurance policy number
  - Unique identifier for the insurance contract
  - Format varies by insurer
- `vigencia_seguro` (Date, Not Null): Insurance expiration date
  - Critical for legal compliance
  - Used for renewal alerts

#### B) Optional Attributes (Enhanced Fields)

- `kilometraje_actual` (Integer, Optional): Current odometer reading in kilometers
  - Non-negative integer
  - Updated during maintenance records
- `tipo_combustible` (Enum, Optional): Type of fuel
  - `DIESEL`: Standard diesel fuel
  - `NATURAL_GAS`: Liquefied or compressed natural gas
  - `ELECTRIC`: Electric/battery powered
  - Default (if specified): `DIESEL`
- `rendimiento_km_litro` (Float, Optional): Fuel efficiency
  - Kilometers per liter/gallon
  - Used for route planning and cost analysis
- `gps_id` (String, Optional): GPS tracker identifier
  - Device ID for telematics system integration
  - Used for real-time location tracking
- `base_operativa` (String, Optional): Home base/terminal location
  - Example: "CDMX Central", "Monterrey Hub", "Guadalajara Terminal"
  - Used for operational logistics

**Field Constraints:**
- `placa`: Must pass Mexican license plate format validation
- `numero_economico`: Must be unique, typically alphanumeric
- `anno`: Must be between 1990 and current year (inclusive)
- `capacidad_carga_kg`: Must be positive number (> 0)
- `numero_serie`: Must be unique, 17 characters (VIN standard)
- `vigencia_seguro`: Must be a future date or today
- `kilometraje_actual`: Must be non-negative if provided
- `rendimiento_km_litro`: Must be positive if provided

**Example Document:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439011"),
  "placa": "ABC-1234",
  "numero_economico": "FLT-0001",
  "marca": "Kenworth",
  "modelo": "T680",
  "anno": 2022,
  "tipo_vehiculo": "TRACTOR_TRUCK",
  "capacidad_carga_kg": 25000.0,
  "numero_serie": "1XKWDB0X97J156743",
  "estado_vehiculo": "ACTIVE",
  "fecha_alta": "2022-03-15T10:00:00Z",
  "ultima_verificacion": "2025-12-20T14:30:00Z",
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

### MaintenanceRecord (maintenance_records collection)
Tracks maintenance history and schedules for vehicles.

**Fields:**
- `_id` (ObjectId): MongoDB auto-generated unique identifier
- `vehicle_id` (ObjectId, Not Null): Reference to Vehicle document
- `tipo_mantenimiento` (Enum, Not Null): Type of maintenance
  - `ROUTINE`: Regular scheduled maintenance
  - `REPAIR`: Emergency or issue-based repair
  - `INSPECTION`: Safety or regulatory inspection
  - `TIRE_REPLACEMENT`: Tire service
  - `ENGINE_SERVICE`: Engine-specific work
- `descripcion` (String, Not Null): Details of maintenance performed
- `kilometraje_servicio` (Integer, Not Null): Vehicle mileage when service occurred
- `costo_mxn` (Decimal, Optional): Cost in Mexican Pesos
- `fecha_servicio` (Date, Not Null): Date maintenance was performed
- `proxima_fecha_servicio` (Date, Optional): Scheduled next maintenance date
- `nombre_tecnico` (String, Optional): Name of technician
- `piezas_reemplazadas` (String, Optional): List of replaced parts
- `createdAt` (DateTime, Not Null): Record creation timestamp
- `updatedAt` (DateTime, Not Null): Last update timestamp

**Field Constraints:**
- Service date must be in the past or today
- Cost must be non-negative if provided
- Mileage must be non-negative

**Example Document:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439012"),
  "vehicle_id": ObjectId("507f1f77bcf86cd799439011"),
  "tipo_mantenimiento": "ROUTINE",
  "descripcion": "Cambio de aceite y filtros",
  "kilometraje_servicio": 125000,
  "costo_mxn": 1500.00,
  "fecha_servicio": "2025-12-20",
  "proxima_fecha_servicio": "2026-03-20",
  "nombre_tecnico": "Juan López",
  "piezas_reemplazadas": "Aceite 15W-40, Filtro de aire, Filtro de aceite",
  "createdAt": "2025-12-20T14:30:00Z",
  "updatedAt": "2025-12-20T14:30:00Z"
}
```

### Driver (drivers collection)
Represents a driver in the fleet management system.

**Fields:**
- `_id` (ObjectId): MongoDB auto-generated unique identifier
- `nombre` (String, Not Null): Driver's first name
- `apellido` (String, Not Null): Driver's last name
- `email` (String, Unique, Not Null): Driver's email address
- `telefono` (String, Not Null): Contact phone number (Mexican format)
- `numero_licencia` (String, Unique, Not Null): Mexican driver's license number
- `vigencia_licencia` (Date, Not Null): Expiration date of driver's license
- `fecha_contratacion` (Date, Not Null): Date driver was hired
- `estado_conductor` (Enum, Not Null): Driver operational status
  - `ACTIVE`: Available for assignments
  - `ON_LEAVE`: Temporarily unavailable
  - `SUSPENDED`: Not permitted to drive
  - `INACTIVE`: No longer employed
- `anos_experiencia` (Integer, Not Null): Years of driving experience
- `calificacion_seguridad` (Decimal, Optional, Range 0-5): Safety performance rating
- `notas` (String, Optional): Additional information
- `createdAt` (DateTime, Not Null): Record creation timestamp
- `updatedAt` (DateTime, Not Null): Last update timestamp

**Field Constraints:**
- Email must be valid format
- Phone number must follow Mexican format
- License expiry date must be in the future
- Experience years must be non-negative
- Safety rating (if provided) must be between 0 and 5

**Example Document:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439013"),
  "nombre": "Carlos",
  "apellido": "Ramírez",
  "email": "carlos.ramirez@company.mx",
  "telefono": "+52-55-1234-5678",
  "numero_licencia": "LIC-MX-123456",
  "vigencia_licencia": "2028-06-15",
  "fecha_contratacion": "2020-01-10",
  "estado_conductor": "ACTIVE",
  "anos_experiencia": 12,
  "calificacion_seguridad": 4.8,
  "notas": "Excelente registro de seguridad",
  "createdAt": "2020-01-10T09:00:00Z",
  "updatedAt": "2025-01-28T15:00:00Z"
}
```

### VehicleAssignment (assignments collection)
Links drivers to vehicles for trips/routes.

**Fields:**
- `_id` (ObjectId): MongoDB auto-generated unique identifier
- `vehicle_id` (ObjectId, Not Null): Reference to Vehicle
- `driver_id` (ObjectId, Not Null): Reference to Driver
- `fecha_asignacion` (Date, Not Null): Date of assignment
- `fecha_retorno_esperada` (Date, Optional): Expected return date
- `fecha_retorno_actual` (Date, Optional): Actual return date
- `estado_asignacion` (Enum, Not Null): Assignment status
  - `PENDING`: Awaiting start
  - `ACTIVE`: Currently assigned
  - `COMPLETED`: Assignment finished
  - `CANCELLED`: Assignment cancelled
- `nombre_ruta` (String, Optional): Name or description of route
- `distancia_km` (Decimal, Optional): Trip distance in kilometers
- `notas` (String, Optional): Trip notes
- `createdAt` (DateTime, Not Null): Record creation timestamp
- `updatedAt` (DateTime, Not Null): Last update timestamp

**Field Constraints:**
- Actual return date must be after or equal to assignment date
- Expected return date must be after assignment date
- Distance must be non-negative if provided
- Only one active assignment per vehicle at a time

**Example Document:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439014"),
  "vehicle_id": ObjectId("507f1f77bcf86cd799439011"),
  "driver_id": ObjectId("507f1f77bcf86cd799439013"),
  "fecha_asignacion": "2026-01-28",
  "fecha_retorno_esperada": "2026-02-05",
  "fecha_retorno_actual": null,
  "estado_asignacion": "ACTIVE",
  "nombre_ruta": "CDMX - Monterrey",
  "distancia_km": 880.5,
  "notas": "Carga regular de mercancías",
  "createdAt": "2026-01-28T08:00:00Z",
  "updatedAt": "2026-01-28T08:00:00Z"
}
```

## Data Relationships

```
Vehicle (1) ──→ (Many) MaintenanceRecord
Vehicle (1) ──→ (Many) VehicleAssignment
Driver  (1) ──→ (Many) VehicleAssignment
```

## MongoDB Indexes

**vehicles collection:**
- `db.vehicles.createIndex({ "placa": 1 }, { unique: true })`
- `db.vehicles.createIndex({ "numero_economico": 1 }, { unique: true })`
- `db.vehicles.createIndex({ "numero_serie": 1 }, { unique: true })`
- `db.vehicles.createIndex({ "estado_vehiculo": 1 })`
- `db.vehicles.createIndex({ "tipo_vehiculo": 1 })`
- `db.vehicles.createIndex({ "vigencia_seguro": 1 })`

**maintenance_records collection:**
- `db.maintenance_records.createIndex({ "vehicle_id": 1 })`
- `db.maintenance_records.createIndex({ "fecha_servicio": -1 })`
- `db.maintenance_records.createIndex({ "vehicle_id": 1, "fecha_servicio": -1 })`

**drivers collection:**
- `db.drivers.createIndex({ "numero_licencia": 1 }, { unique: true })`
- `db.drivers.createIndex({ "email": 1 }, { unique: true })`
- `db.drivers.createIndex({ "estado_conductor": 1 })`
- `db.drivers.createIndex({ "vigencia_licencia": 1 })`

**assignments collection:**
- `db.assignments.createIndex({ "vehicle_id": 1 })`
- `db.assignments.createIndex({ "driver_id": 1 })`
- `db.assignments.createIndex({ "estado_asignacion": 1 })`
- `db.assignments.createIndex({ "vehicle_id": 1, "estado_asignacion": 1 })`

## Data Validation Rules

### Vehicle Validation
1. **placa**: Matches Mexican license plate format (e.g., ABC-1234 or ABC1234)
2. **numero_economico**: Alphanumeric, unique across fleet
3. **anno**: Integer between 1990 and current year
4. **capacidad_carga_kg**: Positive number
5. **numero_serie**: 17-character VIN, unique
6. **vigencia_seguro**: Must be future date or today

### MaintenanceRecord Validation
1. **fecha_servicio**: Past or today
2. **costo_mxn**: Non-negative number if provided
3. **kilometraje_servicio**: Non-negative integer
4. **vehicle_id**: Must reference existing vehicle

### Driver Validation
1. **email**: Valid email format, unique
2. **telefono**: Mexican phone format validation
3. **vigencia_licencia**: Future date
4. **anos_experiencia**: Non-negative integer
5. **calificacion_seguridad**: Number between 0 and 5 if provided

### VehicleAssignment Validation
1. **fecha_asignacion**: Valid date
2. **fecha_retorno_esperada**: After assignment date if provided
3. **fecha_retorno_actual**: After or equal to assignment date if provided
4. **distancia_km**: Non-negative if provided
5. **vehicle_id** and **driver_id**: Must reference existing documents

## Audit Trail

All collections include `createdAt` and `updatedAt` timestamps to maintain an audit trail of changes. These should be automatically managed by the application.
