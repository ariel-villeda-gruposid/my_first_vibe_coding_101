"""Configuration module for the Fleet Management API."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""

    # MongoDB Configuration
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "fleet_management"
    
    # API Configuration
    api_title: str = "Fleet Management API"
    api_version: str = "1.0.0"
    api_description: str = "RESTful API for managing Mexican truck transportation fleet"
    debug: bool = False
    
    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = False


settings = Settings()
