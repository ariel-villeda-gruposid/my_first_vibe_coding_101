"""Database __init__ module."""

from src.database.connection import (
    connect_to_mongo,
    close_mongo_connection,
    get_database,
    create_indexes,
)

__all__ = [
    "connect_to_mongo",
    "close_mongo_connection",
    "get_database",
    "create_indexes",
]
