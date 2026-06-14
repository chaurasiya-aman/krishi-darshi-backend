"""
Scan model - represents a record of a disease detection scan performed
by a farmer using the Detection page.
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.db.database import Base


class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)
    # farmer_id is nullable since frontend may not have auth yet
    farmer_id = Column(Integer, ForeignKey("farmers.id"), nullable=True)
    image_path = Column(String, nullable=False)
    disease_name = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    severity = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
