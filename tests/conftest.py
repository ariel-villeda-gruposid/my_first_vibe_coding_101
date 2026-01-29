"""Pytest configuration and fixtures."""

import pytest
from fastapi.testclient import TestClient
from mongomock import MongoClient
from unittest.mock import patch, MagicMock
from datetime import datetime, date

from src.main import app
from src.database import get_database


@pytest.fixture(scope="session")
def mock_mongodb():
    """Create a mock MongoDB client."""
    return MongoClient()


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def mock_db(mock_mongodb):
    """Create and setup mock database."""
    db = mock_mongodb["fleet_management"]
    
    # Create vehicles collection with indexes
    vehicles = db["vehicles"]
    
    # Reset collection
    if "vehicles" in db.list_collection_names():
        db.drop_collection("vehicles")
    
    # Create indexes
    vehicles.create_index("placa", unique=True)
    vehicles.create_index("numero_economico", unique=True)
    vehicles.create_index("numero_serie", unique=True)
    
    return db


@pytest.fixture
def sample_vehicle():
    """Create a sample vehicle data."""
    return {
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
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow(),
    }


@pytest.fixture
def autouse_mock_db(mock_db):
    """Auto-use mock database for all tests."""
    with patch("src.database.get_database", return_value=mock_db):
        yield mock_db
