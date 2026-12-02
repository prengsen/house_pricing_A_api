"""Endpoint de predicción de SalePrice."""

from datetime import datetime, timezone

from fastapi import APIRouter

from app.schemas.prediction import HouseFeatures, PredictionResponse
from app.services.model import predict_one

router = APIRouter()


@router.post("/predict_one_row", response_model=PredictionResponse)
def predict_one_row(house: HouseFeatures) -> PredictionResponse:
    """Predice SalePrice para una vivienda (una fila con las columnas crudas)."""
    timestamp = datetime.now(timezone.utc)
    return PredictionResponse(prediccion=predict_one(house), timestamp=timestamp)
