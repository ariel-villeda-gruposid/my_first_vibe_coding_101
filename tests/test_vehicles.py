"""Tests for vehicle endpoints."""

import pytest
from fastapi.testclient import TestClient
from datetime import datetime
from bson import ObjectId

from src.main import app
from src.schemas import VehicleCreate


client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint."""
    
    def test_health_check_success(self, autouse_mock_db):
        """Test health check endpoint returns 200 when healthy."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["database_connection"] == "connected"
        assert data["version"] == "1.0.0"
        assert "timestamp" in data
        assert isinstance(data["timestamp"], str)
    
    def test_health_response_format(self, autouse_mock_db):
        """Test health check response has correct format."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        # Verify all required fields present
        assert "status" in data
        assert "database_connection" in data
        assert "version" in data
        assert "timestamp" in data
        # Verify field types
        assert isinstance(data["status"], str)
        assert isinstance(data["database_connection"], str)
        assert isinstance(data["version"], str)


class TestVehicleListEndpoint:
    """Tests for GET /api/v1/vehicles endpoint."""
    
    def test_list_vehicles_empty(self, autouse_mock_db):
        """Test listing vehicles when collection is empty."""
        response = client.get("/api/v1/vehicles")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"] == []
        assert data["pagination"]["total"] == 0
        assert data["pagination"]["limit"] == 20
        assert data["pagination"]["skip"] == 0
    
    def test_list_vehicles_with_data(self, autouse_mock_db, sample_vehicle):
        """Test listing vehicles with data."""
        # Insert sample vehicle
        autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        
        response = client.get("/api/v1/vehicles")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) == 1
        assert data["pagination"]["total"] == 1
    
    def test_list_vehicles_with_pagination(self, autouse_mock_db, sample_vehicle):
        """Test pagination parameters."""
        # Insert multiple vehicles
        for i in range(5):
            vehicle = sample_vehicle.copy()
            vehicle["placa"] = f"ABC-{1234 + i}"
            vehicle["numero_economico"] = f"FLT-{i:04d}"
            vehicle["numero_serie"] = f"1XKWDB0X97J15674{i}"
            autouse_mock_db["vehicles"].insert_one(vehicle)
        
        response = client.get("/api/v1/vehicles?limit=2&skip=1")
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 2
        assert data["pagination"]["limit"] == 2
        assert data["pagination"]["skip"] == 1
        assert data["pagination"]["has_more"] is True
    
    def test_list_vehicles_with_status_filter(self, autouse_mock_db, sample_vehicle):
        """Test filtering by vehicle status."""
        # Insert vehicles with different statuses
        vehicle1 = sample_vehicle.copy()
        vehicle1["estado_vehiculo"] = "ACTIVE"
        
        vehicle2 = sample_vehicle.copy()
        vehicle2["placa"] = "XYZ-5678"
        vehicle2["numero_economico"] = "FLT-0002"
        vehicle2["numero_serie"] = "2XKWDB0X97J156743"
        vehicle2["estado_vehiculo"] = "IN_MAINTENANCE"
        
        autouse_mock_db["vehicles"].insert_one(vehicle1)
        autouse_mock_db["vehicles"].insert_one(vehicle2)
        
        response = client.get("/api/v1/vehicles?estado_vehiculo=ACTIVE")
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["estado_vehiculo"] == "ACTIVE"


class TestVehicleGetEndpoint:
    """Tests for GET /api/v1/vehicles/{id} endpoint."""
    
    def test_get_vehicle_success(self, autouse_mock_db, sample_vehicle):
        """Test getting a vehicle by ID."""
        result = autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        vehicle_id = str(result.inserted_id)
        
        response = client.get(f"/api/v1/vehicles/{vehicle_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["_id"] == vehicle_id
        assert data["data"]["placa"] == "ABC-1234"
    
    def test_get_vehicle_not_found(self):
        """Test getting a non-existent vehicle."""
        fake_id = str(ObjectId())
        response = client.get(f"/api/v1/vehicles/{fake_id}")
        assert response.status_code == 404
        data = response.json()
        assert data["success"] is False
        assert "not found" in data["error"]["detail"].lower()
    
    def test_get_vehicle_invalid_id(self):
        """Test getting a vehicle with invalid ID format."""
        response = client.get("/api/v1/vehicles/invalid_id")
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False


class TestVehicleCreateEndpoint:
    """Tests for POST /api/v1/vehicles endpoint."""
    
    def test_create_vehicle_success(self, autouse_mock_db):
        """Test creating a vehicle."""
        vehicle_data = {
            "placa": "ABC-1234",
            "numero_economico": "FLT-0001",
            "marca": "Kenworth",
            "modelo": "T680",
            "anno": 2022,
            "tipo_vehiculo": "TRACTOR_TRUCK",
            "capacidad_carga_kg": 25000.0,
            "numero_serie": "1XKWDB0X97J156743",
            "fecha_alta": "2022-03-15",
            "ultima_verificacion": "2025-12-20",
            "poliza_seguro": "POL-2025-001234",
            "vigencia_seguro": "2026-12-31",
        }
        
        response = client.post("/api/v1/vehicles", json=vehicle_data)
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert "_id" in data["data"]
        assert data["data"]["placa"] == "ABC-1234"
        assert data["data"]["estado_vehiculo"] == "ACTIVE"
    
    def test_create_vehicle_duplicate_placa(self, autouse_mock_db, sample_vehicle):
        """Test creating a vehicle with duplicate placa."""
        # Insert first vehicle
        autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        
        # Try to create with same placa
        vehicle_data = {
            "placa": "ABC-1234",  # Same as sample
            "numero_economico": "FLT-0002",
            "marca": "Volvo",
            "modelo": "FH16",
            "anno": 2023,
            "tipo_vehiculo": "RIGID_TRUCK",
            "capacidad_carga_kg": 20000.0,
            "numero_serie": "2XKWDB0X97J156743",
            "fecha_alta": "2023-01-15",
            "ultima_verificacion": "2025-12-20",
            "poliza_seguro": "POL-2025-002234",
            "vigencia_seguro": "2026-12-31",
        }
        
        response = client.post("/api/v1/vehicles", json=vehicle_data)
        assert response.status_code == 409
        data = response.json()
        assert data["success"] is False
    
    def test_create_vehicle_invalid_data(self, autouse_mock_db):
        """Test creating a vehicle with invalid data."""
        vehicle_data = {
            "placa": "ABC",  # Too short
            "numero_economico": "FLT-0001",
            "marca": "Kenworth",
            "modelo": "T680",
            "anno": 1980,  # Too old
            "tipo_vehiculo": "TRACTOR_TRUCK",
            "capacidad_carga_kg": -100,  # Negative
            "numero_serie": "SHORT",  # Too short
            "fecha_alta": "2022-03-15",
            "ultima_verificacion": "2025-12-20",
            "poliza_seguro": "POL-2025-001234",
            "vigencia_seguro": "2026-12-31",
        }
        
        response = client.post("/api/v1/vehicles", json=vehicle_data)
        assert response.status_code in [400, 422]


class TestVehicleUpdateEndpoint:
    """Tests for PUT /api/v1/vehicles/{id} endpoint."""
    
    def test_update_vehicle_success(self, autouse_mock_db, sample_vehicle):
        """Test updating a vehicle."""
        result = autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        vehicle_id = str(result.inserted_id)
        
        update_data = {
            "kilometraje_actual": 150000,
            "estado_vehiculo": "IN_MAINTENANCE",
        }
        
        response = client.put(f"/api/v1/vehicles/{vehicle_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["kilometraje_actual"] == 150000
        assert data["data"]["estado_vehiculo"] == "IN_MAINTENANCE"
    
    def test_update_vehicle_not_found(self):
        """Test updating a non-existent vehicle."""
        fake_id = str(ObjectId())
        update_data = {"kilometraje_actual": 150000}
        
        response = client.put(f"/api/v1/vehicles/{fake_id}", json=update_data)
        assert response.status_code == 404
        data = response.json()
        assert data["success"] is False
    
    def test_update_vehicle_no_changes(self, autouse_mock_db, sample_vehicle):
        """Test updating a vehicle with no changes."""
        result = autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        vehicle_id = str(result.inserted_id)
        
        response = client.put(f"/api/v1/vehicles/{vehicle_id}", json={})
        assert response.status_code == 400


class TestVehicleDeleteEndpoint:
    """Tests for DELETE /api/v1/vehicles/{id} endpoint."""
    
    def test_delete_vehicle_success(self, autouse_mock_db, sample_vehicle):
        """Test deleting a vehicle."""
        result = autouse_mock_db["vehicles"].insert_one(sample_vehicle)
        vehicle_id = str(result.inserted_id)
        
        response = client.delete(f"/api/v1/vehicles/{vehicle_id}")
        assert response.status_code == 204
        
        # Verify deletion
        vehicle = autouse_mock_db["vehicles"].find_one({"_id": ObjectId(vehicle_id)})
        assert vehicle is None
    
    def test_delete_vehicle_not_found(self):
        """Test deleting a non-existent vehicle."""
        fake_id = str(ObjectId())
        response = client.delete(f"/api/v1/vehicles/{fake_id}")
        assert response.status_code == 404
