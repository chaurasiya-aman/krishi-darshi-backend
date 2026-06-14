"""
Database configuration module.
Sets up SQLAlchemy engine, session, and declarative base for SQLite.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# SQLite database URL - file stored in backend root directory
SQLALCHEMY_DATABASE_URL = "sqlite:///./plant_app.db"

# create_engine with check_same_thread=False is required for SQLite
# to allow usage across multiple threads (FastAPI handles requests concurrently)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal class - each instance will be a database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all ORM models to inherit from
Base = declarative_base()


def get_db():
    """
    Dependency function that provides a database session to routes.
    Ensures the session is closed after the request completes.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
