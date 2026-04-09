"""FastAPI service for churn prediction: health check and /predict endpoint."""

import os
import logging
from contextlib import asynccontextmanager

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException, Request

from schema import PredictRequest, PredictResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MODEL_PATH = os.getenv("MODEL_PATH", "model.joblib")
MODEL_VERSION = os.getenv("MODEL_VERSION", "dev")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the churn model at startup; clear it on shutdown."""
    if os.path.exists(MODEL_PATH):
        app.state.churn_model = joblib.load(MODEL_PATH)
        logger.info("Model loaded from %s", MODEL_PATH)
    else:
        app.state.churn_model = None
        logger.warning("Model file not found at %s — /predict will return 503", MODEL_PATH)
    yield
    app.state.churn_model = None


app = FastAPI(title="Churn Prediction API", version=MODEL_VERSION, lifespan=lifespan)


@app.get("/health")
def health(request: Request):
    """Return API liveness and whether a model is loaded."""
    churn_model = request.app.state.churn_model
    return {
        "status": "ok",
        "model_loaded": churn_model is not None,
        "model_version": MODEL_VERSION,
    }


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest, request: Request):
    """Predict churn from customer features; 503 if no model is loaded."""
    churn_model = request.app.state.churn_model
    if churn_model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")

    contract_map = {"Month-to-month": 0, "One year": 1, "Two year": 2}
    features = np.array([[
        req.tenure,
        req.monthly_charges,
        req.total_charges,
        contract_map.get(req.contract, 0),
        int(req.paperless_billing),
    ]])

    proba = float(churn_model.predict_proba(features)[0][1])
    return PredictResponse(
        churn=proba >= 0.5,
        probability=round(proba, 4),
        model_version=MODEL_VERSION,
    )
