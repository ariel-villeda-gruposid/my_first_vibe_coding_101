"""Schemas __init__ module."""

from src.schemas.vehicle import (
    VehicleCreate,
    VehicleUpdate,
    VehicleResponse,
    VehicleBase,
    PaginationParams,
    VehicleListResponse,
    SuccessResponse,
    ErrorResponse,
    HealthResponse,
    VehicleTypeEnum,
    VehicleStatusEnum,
    FuelTypeEnum,
)

__all__ = [
    "VehicleCreate",
    "VehicleUpdate",
    "VehicleResponse",
    "VehicleBase",
    "PaginationParams",
    "VehicleListResponse",
    "SuccessResponse",
    "ErrorResponse",
    "HealthResponse",
    "VehicleTypeEnum",
    "VehicleStatusEnum",
    "FuelTypeEnum",
]
