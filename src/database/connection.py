"""Database connection management module."""

from pymongo import MongoClient
from pymongo.database import Database
from src.config import settings
from typing import Optional

# Global database instance
_db: Optional[Database] = None


def connect_to_mongo() -> Database:
    """
    Connect to MongoDB and return the database instance.
    
    Returns:
        Database: MongoDB database instance
    """
    global _db
    client = MongoClient(settings.mongodb_url)
    _db = client[settings.database_name]
    
    # Create indexes
    create_indexes()
    
    return _db


def close_mongo_connection() -> None:
    """Close MongoDB connection."""
    global _db
    if _db is not None:
        _db.client.close()
        _db = None


def get_database() -> Database:
    """
    Get the current database instance.
    
    Returns:
        Database: MongoDB database instance
        
    Raises:
        RuntimeError: If database is not connected
    """
    if _db is None:
        raise RuntimeError("Database not connected. Call connect_to_mongo() first.")
    return _db


def create_indexes() -> None:
    """Create necessary indexes in MongoDB collections."""
    db = get_database()
    
    # Vehicles collection indexes
    vehicles = db["vehicles"]
    vehicles.create_index("placa", unique=True)
    vehicles.create_index("numero_economico", unique=True)
    vehicles.create_index("numero_serie", unique=True)
    vehicles.create_index("estado_vehiculo")
    vehicles.create_index("tipo_vehiculo")
    vehicles.create_index("vigencia_seguro")
    vehicles.create_index([("createdAt", -1)])
