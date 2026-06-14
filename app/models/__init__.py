"""
Import all ORM models here so that Base.metadata.create_all()
in main.py can discover and create all tables.
"""

from app.models.farmer import Farmer
from app.models.scan import Scan
from app.models.report import DiseaseReport

__all__ = ["Farmer", "Scan", "DiseaseReport"]
