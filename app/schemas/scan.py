"""
Schemas for the /api/scans endpoint (Scan History feature).
"""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ScanOut(BaseModel):
    """
    Response shape for a single scan record returned by GET /api/scans.
    """
    id: int
    farmer_id: Optional[int] = None
    image_path: str
    disease_name: str
    confidence: float
    severity: str
    created_at: datetime

    class Config:
        from_attributes = True  # allows creation directly from SQLAlchemy model instances
