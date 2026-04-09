"""Pydantic models for the churn prediction API request and response bodies."""

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    """Input payload for POST /predict: customer attributes used to score churn."""

    tenure: float = Field(..., ge=0, description="Months as customer")
    monthly_charges: float = Field(..., gt=0)
    total_charges: float = Field(..., ge=0)
    contract: str = Field(..., pattern="^(Month-to-month|One year|Two year)$")
    paperless_billing: bool
    payment_method: str

    model_config = {"json_schema_extra": {"example": {
        "tenure": 12,
        "monthly_charges": 65.5,
        "total_charges": 786.0,
        "contract": "Month-to-month",
        "paperless_billing": True,
        "payment_method": "Electronic check",
    }}}


class PredictResponse(BaseModel):
    """Output of churn scoring: binary decision, calibrated probability, and model id."""

    churn: bool
    probability: float = Field(..., ge=0.0, le=1.0)
    model_version: str
