"""
Schemas for the /api/reports endpoint (Community page feature).
"""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ReportCreate(BaseModel):
    """
    Request body shape for POST /api/reports - creating a new
    community disease report.
    """
    farmer_id: Optional[int] = None
    disease_name: str
    crop_type: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    description: Optional[str] = None


class ReportOut(BaseModel):
    """
    Response shape for a single disease report returned by GET /api/reports.
    """
    id: int
    farmer_id: Optional[int] = None
    disease_name: str
    crop_type: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
