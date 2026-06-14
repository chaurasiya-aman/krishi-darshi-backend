"""
Scans Route
===========
Implements GET /api/scans - the Scan History feature.
Returns all previously recorded disease detection scans.
"""

from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db.database import get_db
from app.models.scan import Scan
from app.schemas.scan import ScanOut

router = APIRouter()


@router.get("/scans", response_model=List[ScanOut])
def get_scans(db: Session = Depends(get_db)):
    """
    Returns all scan records, most recent first.
    """
    scans = db.query(Scan).order_by(desc(Scan.created_at)).all()
    return scans
