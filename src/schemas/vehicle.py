"""Pydantic schemas for request/response validation."""

from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict
from pydantic_core import core_schema
from typing import Optional, List, Any
from datetime import date, datetime
from enum import Enum
from bson import ObjectId


class PyObjectId(ObjectId):
    """Custom ObjectId type for Pydantic."""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, ObjectId):
            return v
        if isinstance(v, str):
            return ObjectId(v)
        raise TypeError(f"Invalid ObjectId: {v}")

    def __repr__(self):
        return f"ObjectId('{self}'')"


class VehicleTypeEnum(str, Enum):
    """Vehicle type enumeration."""
    TRACTOR_TRUCK = "TRACTOR_TRUCK"
    RIGID_TRUCK = "RIGID_TRUCK"
    TRAILER = "TRAILER"
    DOLLY = "DOLLY"


class VehicleStatusEnum(str, Enum):
    """Vehicle status enumeration."""
    ACTIVE = "ACTIVE"
    IN_MAINTENANCE = "IN_MAINTENANCE"
    OUT_OF_SERVICE = "OUT_OF_SERVICE"


class FuelTypeEnum(str, Enum):
    """Fuel type enumeration."""
    DIESEL = "DIESEL"
    NATURAL_GAS = "NATURAL_GAS"
    ELECTRIC = "ELECTRIC"


class VehicleBase(BaseModel):
    """Base vehicle schema with common fields."""
    
    model_config = ConfigDict(
        json_encoders={
            date: lambda v: v.isoformat() if v else None,
            datetime: lambda v: v.isoformat() if v else None,
        },
        populate_by_name=True,
    )
    
    placa: str = Field(..., min_length=5, max_length=10, description="Mexican license plate")
    numero_economico: str = Field(..., min_length=1, max_length=20, description="Internal fleet number")
    marca: str = Field(..., min_length=1, max_length=50, description="Vehicle brand")
    modelo: str = Field(..., min_length=1, max_length=50, description="Vehicle model")
    anno: int = Field(..., ge=1990, description="Year of manufacture")
    tipo_vehiculo: VehicleTypeEnum = Field(..., description="Type of vehicle")
    capacidad_carga_kg: float = Field(..., gt=0, description="Load capacity in kilograms")
    numero_serie: str = Field(..., min_length=17, max_length=17, description="VIN - Vehicle Identification Number")
    fecha_alta: date = Field(..., description="Date vehicle was added to fleet")
    ultima_verificacion: date = Field(..., description="Last inspection/verification date")
    poliza_seguro: str = Field(..., min_length=1, description="Insurance policy number")
    vigencia_seguro: date = Field(..., description="Insurance expiration date")
    estado_vehiculo: VehicleStatusEnum = Field(default=VehicleStatusEnum.ACTIVE, description="Vehicle status")
    
    # Optional fields
    kilometraje_actual: Optional[int] = Field(default=None, ge=0, description="Current odometer reading in km")
    tipo_combustible: Optional[FuelTypeEnum] = Field(default=None, description="Type of fuel")
    rendimiento_km_litro: Optional[float] = Field(default=None, gt=0, description="Fuel efficiency")
    gps_id: Optional[str] = Field(default=None, description="GPS tracker identifier")
    base_operativa: Optional[str] = Field(default=None, description="Home base/terminal location")

    @field_validator("numero_serie")
    @classmethod
    def validate_vin(cls, v: str) -> str:
        """Validate VIN format (17 characters)."""
        if len(v) != 17:
            raise ValueError("VIN must be exactly 17 characters")
        return v.upper()

    @field_validator("placa")
    @classmethod
    def validate_placa(cls, v: str) -> str:
        """Validate Mexican license plate format."""
        # Mexican plates format: ABC-1234 or ABC1234
        v = v.upper()
        if len(v) < 5:
            raise ValueError("License plate must be at least 5 characters")
        return v


class VehicleCreate(VehicleBase):
    """Schema for creating a vehicle."""
    pass


class VehicleUpdate(BaseModel):
    """Schema for updating a vehicle."""
    
    placa: Optional[str] = Field(None, min_length=5, max_length=10)
    numero_economico: Optional[str] = Field(None, min_length=1, max_length=20)
    marca: Optional[str] = Field(None, min_length=1, max_length=50)
    modelo: Optional[str] = Field(None, min_length=1, max_length=50)
    anno: Optional[int] = Field(None, ge=1990)
    tipo_vehiculo: Optional[VehicleTypeEnum] = None
    capacidad_carga_kg: Optional[float] = Field(None, gt=0)
    numero_serie: Optional[str] = Field(None, min_length=17, max_length=17)
    fecha_alta: Optional[date] = None
    ultima_verificacion: Optional[date] = None
    poliza_seguro: Optional[str] = Field(None, min_length=1)
    vigencia_seguro: Optional[date] = None
    estado_vehiculo: Optional[VehicleStatusEnum] = None
    kilometraje_actual: Optional[int] = Field(None, ge=0)
    tipo_combustible: Optional[FuelTypeEnum] = None
    rendimiento_km_litro: Optional[float] = Field(None, gt=0)
    gps_id: Optional[str] = None
    base_operativa: Optional[str] = None


class VehicleResponse(VehicleBase):
    """Schema for vehicle response."""
    
    model_config = ConfigDict(
        json_encoders={
            date: lambda v: v.isoformat() if v else None,
            datetime: lambda v: v.isoformat() if v else None,
        },
        populate_by_name=True,
        json_schema_extra={
            "example": {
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
        }
    )
    
    id: PyObjectId = Field(alias="_id")
    createdAt: datetime
    updatedAt: datetime


class PaginationParams(BaseModel):
    """Pagination parameters."""
    
    model_config = ConfigDict(populate_by_name=True)
    
    limit: int = Field(default=20, ge=1, le=100, description="Items per page")
    skip: int = Field(default=0, ge=0, description="Items to skip")


class VehicleListResponse(BaseModel):
    """Response for vehicle list."""
    
    model_config = ConfigDict(
        json_encoders={
            date: lambda v: v.isoformat() if v else None,
            datetime: lambda v: v.isoformat() if v else None,
        },
        populate_by_name=True,
    )
    
    success: bool = True
    data: List[VehicleResponse]
    pagination: dict
    meta: dict


class SuccessResponse(BaseModel):
    """Generic success response."""
    
    model_config = ConfigDict(
        json_encoders={
            date: lambda v: v.isoformat() if v else None,
            datetime: lambda v: v.isoformat() if v else None,
        }
    )
    
    success: bool = True
    data: dict
    meta: dict


class ErrorResponse(BaseModel):
    """Generic error response."""
    
    success: bool = False
    error: dict
    meta: dict


class HealthResponse(BaseModel):
    """Health check response."""
    
    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.isoformat() if v else None,
        }
    )
    
    status: str
    version: str
    database: str
    timestamp: datetime
