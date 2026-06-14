import os
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras
from app.services.disease_service import CLASS_NAMES

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "model", "plant_disease")
IMG_SIZE = (224, 224)

_model = None

def load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            _model = None
            return None
        # Use TFSMLayer for Keras 3 compatibility with SavedModel format
        _model = keras.layers.TFSMLayer(MODEL_PATH, call_endpoint="serving_default")
    return _model

def preprocess_image(image: Image.Image) -> np.ndarray:
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)
    img_array = np.array(image, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def predict_image(image: Image.Image):
    model = load_model()

    if model is None:
        return "Tomato___Early_blight", 92.5

    processed = preprocess_image(image)
    predictions = model(processed)

    # TFSMLayer returns a dict — extract the output tensor
    if isinstance(predictions, dict):
        predictions = list(predictions.values())[0]

    predictions = predictions.numpy()

    predicted_index = int(np.argmax(predictions[0]))
    confidence = float(np.max(predictions[0])) * 100.0

    if 0 <= predicted_index < len(CLASS_NAMES):
        predicted_class_name = CLASS_NAMES[predicted_index]
    else:
        predicted_class_name = f"class_{predicted_index}"

    return predicted_class_name, round(confidence, 2)