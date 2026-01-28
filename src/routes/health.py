"""Health check routes module."""

from fastapi import APIRouter, Response, status as http_status
from datetime import datetime
import json
from src.database import get_database

router = APIRouter(tags=["system"])


@router.get("/health")
async def health_check():
    """
    Health check endpoint to verify API and database connectivity.
    
    Returns:
        - HTTP 200 when all services are operational
        - HTTP 503 when any dependency is unavailable
        
    Response JSON:
        - status: "healthy" or "degraded"
        - database_connection: "connected" or "disconnected"
        - version: API version string
        - timestamp: ISO 8601 timestamp
    """
    database_connection = "disconnected"
    
    try:
        db = get_database()
        # Verify database connectivity with a simple ping
        db.client.admin.command("ping")
        database_connection = "connected"
    except Exception:
        # Database is unavailable
        database_connection = "disconnected"
    
    # Determine overall health status
    is_healthy = database_connection == "connected"
    status = "healthy" if is_healthy else "degraded"
    
    # Build response
    response_data = {
        "status": status,
        "database_connection": database_connection,
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat(),
    }
    
    # Return 200 if healthy, 503 if degraded
    status_code = http_status.HTTP_200_OK if is_healthy else http_status.HTTP_503_SERVICE_UNAVAILABLE
    
    return Response(
        content=json.dumps(response_data),
        media_type="application/json",
        status_code=status_code
    )
