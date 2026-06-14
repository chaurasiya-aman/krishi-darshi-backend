"""
Reports Route
=============
Implements the Community Reports feature:
- POST /api/reports : create a new disease report
- GET  /api/reports : retrieve all disease reports
"""

from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db.database import get_db
from app.models.report import DiseaseReport
from app.schemas.report import ReportCreate, ReportOut

router = APIRouter()


@router.post("/reports", response_model=ReportOut)
def create_report(report: ReportCreate, db: Session = Depends(get_db)):
    """
    Creates a new community disease report and saves it to the database.
    """
    new_report = DiseaseReport(
        farmer_id=report.farmer_id,
        disease_name=report.disease_name,
        crop_type=report.crop_type,
        latitude=report.latitude,
        longitude=report.longitude,
        description=report.description,
    )
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return new_report


@router.get("/reports", response_model=List[ReportOut])
def get_reports(db: Session = Depends(get_db)):
    """
    Returns all community disease reports, most recent first.
    """
    reports = db.query(DiseaseReport).order_by(desc(DiseaseReport.created_at)).all()
    return reports
