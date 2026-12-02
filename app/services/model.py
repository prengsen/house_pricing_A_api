"""Carga del modelo desde models/ y generación de predicciones."""

import joblib
import numpy as np
import pandas as pd

from app.core.config import MODEL_PATH
from app.schemas.prediction import HouseFeatures

_model = None


def load_model() -> None:
    """Carga el pipeline de inferencia una sola vez (se llama al iniciar el API)."""
    global _model
    _model = joblib.load(MODEL_PATH)


def get_model():
    if _model is None:
        raise RuntimeError("El modelo no está cargado.")
    return _model


def _to_dataframe(house: HouseFeatures) -> pd.DataFrame:
    """Convierte una vivienda en un DataFrame de una fila con los nombres originales.

    Las columnas numéricas se fuerzan a float: si un valor llega null, pandas dejaría la
    columna como object y el imputador numérico del pipeline la rechazaría.
    """
    row = house.model_dump(by_alias=True)
    df = pd.DataFrame([row])
    for name, field in HouseFeatures.model_fields.items():
        col = field.alias or name
        if field.annotation in (int | None, float | None):
            df[col] = df[col].astype("float64")
        else:
            df[col] = df[col].astype("object").replace({None: np.nan})
    return df


def predict_one(house: HouseFeatures) -> float:
    """Predice SalePrice (dólares) para una vivienda."""
    return float(get_model().predict(_to_dataframe(house))[0])
