"""Routes __init__ module."""

from src.routes.vehicles import router as vehicles_router
from src.routes.health import router as health_router

__all__ = ["vehicles_router", "health_router"]
