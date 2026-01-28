"""Vehicle routes module."""

from fastapi import APIRouter, HTTPException, Query, Body
from bson import ObjectId
from datetime import datetime, date
from src.database import get_database
from src.schemas import (
    VehicleCreate,
    VehicleUpdate,
    VehicleResponse,
    PaginationParams,
)


def serialize_vehicle(vehicle: dict) -> dict:
    """
    Serialize vehicle document from MongoDB for JSON response.
    
    Converts ObjectId and datetime objects to JSON-serializable formats.
    """
    if not vehicle:
        return vehicle
    
    # Convert ObjectId to string
    if "_id" in vehicle:
        vehicle["_id"] = str(vehicle["_id"])
    
    # Convert datetime objects to ISO format strings
    for key in ["createdAt", "updatedAt"]:
        if key in vehicle and isinstance(vehicle[key], datetime):
            vehicle[key] = vehicle[key].isoformat()
    
    # Convert date objects to ISO format strings
    date_fields = ["fecha_alta", "ultima_verificacion", "vigencia_seguro"]
    for key in date_fields:
        if key in vehicle and isinstance(vehicle[key], (date, str)):
            if isinstance(vehicle[key], date):
                vehicle[key] = vehicle[key].isoformat()
    
    return vehicle


router = APIRouter(prefix="/api/v1/vehicles", tags=["vehicles"])


@router.get("", response_model=dict)
async def list_vehicles(
    limit: int = Query(20, ge=1, le=100, description="Items per page"),
    skip: int = Query(0, ge=0, description="Items to skip"),
    estado_vehiculo: str = Query(None, description="Filter by vehicle status"),
    tipo_vehiculo: str = Query(None, description="Filter by vehicle type"),
) -> dict:
    """
    List all vehicles with pagination and optional filtering.
    
    Args:
        limit: Number of vehicles to return (default: 20, max: 100)
        skip: Number of vehicles to skip (default: 0)
        estado_vehiculo: Optional status filter
        tipo_vehiculo: Optional type filter
        
    Returns:
        dict: Response with vehicle list, pagination info, and metadata
    """
    db = get_database()
    collection = db["vehicles"]
    
    # Build filter
    filter_dict = {}
    if estado_vehiculo:
        filter_dict["estado_vehiculo"] = estado_vehiculo
    if tipo_vehiculo:
        filter_dict["tipo_vehiculo"] = tipo_vehiculo
    
    # Get total count
    total = collection.count_documents(filter_dict)
    
    # Get paginated results sorted by creation date descending
    vehicles = list(
        collection.find(filter_dict)
        .sort("createdAt", -1)
        .skip(skip)
        .limit(limit)
    )
    
    # Serialize all vehicles
    vehicles = [serialize_vehicle(v) for v in vehicles]
    
    return {
        "success": True,
        "data": vehicles,
        "pagination": {
            "total": total,
            "limit": limit,
            "skip": skip,
            "has_more": (skip + limit) < total,
        },
        "meta": {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": "req_" + str(ObjectId()),
        },
    }


@router.get("/{vehicle_id}", response_model=dict)
async def get_vehicle(vehicle_id: str) -> dict:
    """
    Get a single vehicle by ID.
    
    Args:
        vehicle_id: MongoDB ObjectId of the vehicle
        
    Returns:
        dict: Response with vehicle data and metadata
        
    Raises:
        HTTPException: If vehicle not found
    """
    db = get_database()
    collection = db["vehicles"]
    
    # Validate ObjectId format
    try:
        obj_id = ObjectId(vehicle_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid vehicle ID format")
    
    vehicle = collection.find_one({"_id": obj_id})
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Serialize vehicle
    vehicle = serialize_vehicle(vehicle)
    
    return {
        "success": True,
        "data": vehicle,
        "meta": {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": "req_" + str(ObjectId()),
        },
    }


@router.post("", status_code=201, response_model=dict)
async def create_vehicle(vehicle: VehicleCreate = Body(...)) -> dict:
    """
    Create a new vehicle.
    
    Args:
        vehicle: Vehicle data to create
        
    Returns:
        dict: Response with created vehicle and metadata
        
    Raises:
        HTTPException: If validation fails or duplicate key error
    """
    db = get_database()
    collection = db["vehicles"]
    
    # Convert Pydantic model to dict and handle date serialization
    vehicle_dict = vehicle.model_dump(mode='python')
    
    # Convert date objects to ISO format strings for MongoDB
    for key, value in vehicle_dict.items():
        if isinstance(value, date):
            vehicle_dict[key] = value.isoformat()
    
    # Add timestamps
    now = datetime.utcnow()
    vehicle_dict["createdAt"] = now
    vehicle_dict["updatedAt"] = now
    
    try:
        result = collection.insert_one(vehicle_dict)
    except Exception as e:
        if "duplicate" in str(e).lower():
            raise HTTPException(
                status_code=409,
                detail="Vehicle with this placa, numero_economico, or numero_serie already exists",
            )
        raise HTTPException(status_code=400, detail=f"Invalid data: {str(e)}")
    
    # Retrieve and return created vehicle
    created_vehicle = collection.find_one({"_id": result.inserted_id})
    created_vehicle = serialize_vehicle(created_vehicle)
    
    return {
        "success": True,
        "data": created_vehicle,
        "meta": {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": "req_" + str(ObjectId()),
        },
    }


@router.put("/{vehicle_id}", response_model=dict)
async def update_vehicle(
    vehicle_id: str,
    vehicle_update: VehicleUpdate = Body(...),
) -> dict:
    """
    Update an existing vehicle.
    
    Args:
        vehicle_id: MongoDB ObjectId of the vehicle
        vehicle_update: Fields to update
        
    Returns:
        dict: Response with updated vehicle and metadata
        
    Raises:
        HTTPException: If vehicle not found or update fails
    """
    db = get_database()
    collection = db["vehicles"]
    
    # Validate ObjectId format
    try:
        obj_id = ObjectId(vehicle_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid vehicle ID format")
    
    # Prepare update data, removing None values and handling date serialization
    update_dict = {k: v for k, v in vehicle_update.model_dump(mode='python').items() if v is not None}
    
    # Convert date objects to ISO format strings
    for key, value in update_dict.items():
        if isinstance(value, date):
            update_dict[key] = value.isoformat()
    
    if not update_dict:
        raise HTTPException(status_code=400, detail="No fields to update provided")
    
    # Add updated timestamp
    update_dict["updatedAt"] = datetime.utcnow()
    
    try:
        result = collection.update_one(
            {"_id": obj_id},
            {"$set": update_dict},
        )
    except Exception as e:
        if "duplicate" in str(e).lower():
            raise HTTPException(
                status_code=409,
                detail="A vehicle with this placa, numero_economico, or numero_serie already exists",
            )
        raise HTTPException(status_code=400, detail=f"Update failed: {str(e)}")
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Retrieve and return updated vehicle
    updated_vehicle = collection.find_one({"_id": obj_id})
    updated_vehicle = serialize_vehicle(updated_vehicle)
    
    return {
        "success": True,
        "data": updated_vehicle,
        "meta": {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": "req_" + str(ObjectId()),
        },
    }


@router.delete("/{vehicle_id}", status_code=204)
async def delete_vehicle(vehicle_id: str) -> None:
    """
    Delete a vehicle.
    
    Args:
        vehicle_id: MongoDB ObjectId of the vehicle
        
    Raises:
        HTTPException: If vehicle not found
    """
    db = get_database()
    collection = db["vehicles"]
    
    # Validate ObjectId format
    try:
        obj_id = ObjectId(vehicle_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid vehicle ID format")
    
    result = collection.delete_one({"_id": obj_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Vehicle not found")
