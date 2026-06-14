# Plant Disease Detection & Farming Assistant - Backend

A FastAPI backend providing AI-powered plant disease detection, weather
forecasting, scan history, and community disease reports for the React
frontend.

## Project Structure

```
backend/
├── app/
│   ├── routes/
│   │   ├── predict.py      # POST /api/predict
│   │   ├── weather.py       # GET  /api/weather
│   │   ├── scans.py         # GET  /api/scans
│   │   └── reports.py       # POST/GET /api/reports
│   ├── services/
│   │   ├── model_service.py    # TensorFlow model loading & inference
│   │   ├── disease_service.py  # Disease info knowledge base
│   │   └── weather_service.py  # OpenWeatherMap integration
│   ├── models/              # SQLAlchemy ORM models (farmer, scan, report)
│   ├── schemas/              # Pydantic request/response schemas
│   ├── db/
│   │   └── database.py       # SQLite + SQLAlchemy session setup
│   └── main.py                # FastAPI app entrypoint
├── model/
│   └── plant_model.h5         # <-- PLACE YOUR PRETRAINED MODEL HERE
├── uploads/                    # Uploaded leaf images are stored here
├── requirements.txt
└── .env.example
```

## Setup Instructions

### 1. Create a virtual environment

```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your pretrained model

Place your trained Keras model file at:

```
backend/model/plant_model.h5
```

> **Important:** The model's output classes must match the order defined
> in `app/services/disease_service.py` (`CLASS_NAMES`). This file is
> pre-configured for the standard 38-class PlantVillage dataset. If your
> model differs, update `CLASS_NAMES`, `DISEASE_INFO`, and `IMG_SIZE`
> (in `model_service.py`) accordingly.

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenWeatherMap API key (free tier available at
https://openweathermap.org/api):

```
OPENWEATHER_API_KEY=your_actual_api_key_here
```

### 5. Run the server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API base: http://localhost:8000
- Interactive docs (Swagger UI): http://localhost:8000/docs
- Health check: http://localhost:8000/api/health

The SQLite database (`plant_app.db`) and its tables (`farmers`, `scans`,
`disease_reports`) are created automatically on first run.

## API Endpoints

| Method | Endpoint        | Description                              |
|--------|-----------------|-------------------------------------------|
| GET    | /api/health     | Health check                              |
| POST   | /api/predict    | Upload leaf image, get disease prediction |
| GET    | /api/scans      | Get all past scan records                 |
| POST   | /api/reports    | Create a community disease report         |
| GET    | /api/reports    | Get all community disease reports         |
| GET    | /api/weather    | Get weather + disease risk (lat/lon)      |

## Connecting the React Frontend

In your React app, set the backend base URL (e.g. in `.env`):

```
REACT_APP_API_URL=http://localhost:8000
```

Example fetch for the Detection page:

```javascript
const formData = new FormData();
formData.append("file", imageFile);

const response = await fetch(`${process.env.REACT_APP_API_URL}/api/predict`, {
  method: "POST",
  body: formData,
});
const result = await response.json();
// result = { name, affectedCrop, confidence, severity, description, symptoms, treatment, prevention }
```

Example fetch for the Forecast page:

```javascript
const response = await fetch(
  `${process.env.REACT_APP_API_URL}/api/weather?lat=${lat}&lon=${lon}`
);
const weather = await response.json();
// weather = { temperature, humidity, rainfall, diseaseRisk }
```

## Notes

- CORS is enabled for all origins by default for development. Restrict
  `allow_origins` in `app/main.py` to your production frontend URL before
  deploying.
- Uploaded images are saved in `backend/uploads/` and served statically
  at `/uploads/<filename>`.
- No model training occurs in this backend - it performs inference only
  using the pretrained `plant_model.h5`.
