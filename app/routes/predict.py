"""
Predict Route
=============
Implements POST /api/predict - the core Disease Detection feature.

Workflow:
1. Accept an uploaded leaf image (multipart/form-data).
2. Save the image to the uploads/ directory.
3. Run the pretrained model to get a predicted disease class + confidence.
4. Look up detailed disease info (symptoms, treatment, prevention, etc.)
5. Save a Scan record to the database.
6. Return a JSON response matching the frontend's expected format.
"""

import os
import uuid
from datetime import datetime

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from PIL import Image

from app.db.database import get_db
from app.models.scan import Scan
from app.schemas.predict import PredictionResponse
from app.services.model_service import predict_image
from app.services.disease_service import get_disease_info

router = APIRouter()

# Directory where uploaded images are stored
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Allowed image content types
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/jpg", "image/webp"}


@router.post("/predict", response_model=PredictionResponse)
async def predict_disease(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Accepts a leaf image upload, runs disease detection inference,
    stores the scan record, and returns disease details in the
    format expected by the React Detection page.
    """
    # --- Validate file type ---
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file.content_type}. "
                   f"Allowed types: {', '.join(ALLOWED_CONTENT_TYPES)}",
        )

    # --- Save uploaded file to disk with a unique filename ---
    file_extension = os.path.splitext(file.filename)[1] or ".jpg"
    unique_filename = f"{uuid.uuid4().hex}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    try:
        contents = await file.read()
        with open(file_path, "wb") as f:
            f.write(contents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save uploaded file: {str(e)}")

    # --- Open image with Pillow for preprocessing ---
    try:
        image = Image.open(file_path)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image file: {str(e)}")

    # --- Run model inference ---
    try:
        predicted_class, confidence = predict_image(image)
    except FileNotFoundError as e:
        # Model file missing - return a clear error message
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

    # --- Look up disease details from the knowledge base ---
    disease_info = get_disease_info(predicted_class)

    # --- Save scan record to database ---
    scan_record = Scan(
        farmer_id=None,  # No auth implemented; can be extended later
        image_path=os.path.join("uploads", unique_filename),
        disease_name=disease_info["name"],
        confidence=confidence,
        severity=disease_info["severity"],
        created_at=datetime.utcnow(),
    )
    db.add(scan_record)
    db.commit()
    db.refresh(scan_record)

    # --- Build and return response matching frontend's expected shape ---
    return PredictionResponse(
        name=disease_info["name"],
        affectedCrop=disease_info["affectedCrop"],
        confidence=confidence,
        severity=disease_info["severity"],
        description=disease_info["description"],
        symptoms=disease_info["symptoms"],
        treatment=disease_info["treatment"],
        prevention=disease_info["prevention"],
    )
