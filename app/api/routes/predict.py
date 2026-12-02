"""Endpoints de predicción de SalePrice."""

from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, Body

from app.schemas.prediction import HouseFeatures, PredictionResponse, RowPrediction
from app.services.model import predict_many, predict_one

router = APIRouter()


@router.post("/predict_one_row", response_model=PredictionResponse)
def predict_one_row(house: HouseFeatures) -> PredictionResponse:
    """Predice SalePrice para una vivienda (una fila con las columnas crudas)."""
    timestamp = datetime.now(timezone.utc)
    return PredictionResponse(prediccion=predict_one(house), timestamp=timestamp)


@router.post("/predict_multiple_rows", response_model=list[RowPrediction])
def predict_multiple_rows(
    houses: list[HouseFeatures] = Body(..., min_length=1),
) -> list[RowPrediction]:
    """Predice SalePrice para varias viviendas (arreglo de filas con las columnas crudas).

    Devuelve un elemento por fila, en el mismo orden de la entrada, con un UUID propio.
    El timestamp es el momento en que se recibió la solicitud, común a todas las filas.
    """
    timestamp = datetime.now(timezone.utc)
    return [
        RowPrediction(uuid=uuid4(), prediccion=pred, timestamp=timestamp)
        for pred in predict_many(houses)
    ]
