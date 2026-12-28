from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import os


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "diabetes_model.joblib"

app = FastAPI(
    title="Diabetes Prediction API",
    description="A machine-learning demonstration using the supplied diabetes dataset.",
    version="1.0.0"
)

class DiabetesInput(BaseModel):
    gender: str = Field(..., examples=["Female"])
    age: float = Field(..., ge=0, le=120, examples=[45])
    hypertension: int = Field(..., ge=0, le=1, examples=[0])
    heart_disease: int = Field(..., ge=0, le=1, examples=[0])
    smoking_history: str = Field(..., examples=["never"])
    bmi: float = Field(..., ge=0, le=100, examples=[27.5])
    HbA1c_level: float = Field(..., ge=0, le=20, examples=[5.7])
    blood_glucose_level: float = Field(..., ge=0, le=1000, examples=[120])

@app.get("/")
def home():
    return {
        "message": "Diabetes Prediction API is running",
        "docs": "/docs",
        "prediction_endpoint": "/predict"
    }

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": MODEL_PATH.exists()}

@app.post("/predict")
def predict(data: DiabetesInput):
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=503,
            detail="Model file not found. Run `python train.py` first."
        )

    try:
        model = joblib.load(MODEL_PATH)
        input_df = pd.DataFrame([data.model_dump()])
        probability = float(model.predict_proba(input_df)[0][1])
        prediction = int(probability >= 0.5)

        return {
            "prediction": prediction,
            "result": "Diabetes" if prediction == 1 else "No diabetes",
            "diabetes_probability": round(probability, 4),
            "risk_level": (
                "Higher model-estimated probability" if probability >= 0.5
                else "Lower model-estimated probability"
            ),
            "threshold": 0.5,
            "note": (
                "Educational ML output only. This is not a medical diagnosis "
                "or a substitute for advice from a qualified healthcare professional."
            )
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}")
