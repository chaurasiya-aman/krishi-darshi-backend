"""
Schemas for the /api/predict endpoint.
These match exactly the JSON shape expected by the React Detection page.
"""

from pydantic import BaseModel
from typing import List


class PredictionResponse(BaseModel):
    """
    Response shape returned by POST /api/predict.
    Matches the mock data structure already used in the frontend.
    """
    name: str                  # Disease name, e.g. "Early Blight"
    affectedCrop: str          # Crop type, e.g. "Tomato"
    confidence: float          # Confidence percentage (0-100)
    severity: str              # "low" | "medium" | "high"
    description: str           # Short description of the disease
    symptoms: List[str]        # List of visible symptoms
    treatment: List[str]       # List of recommended treatments
    prevention: List[str]      # List of prevention tips

    class Config:
        from_attributes = True
