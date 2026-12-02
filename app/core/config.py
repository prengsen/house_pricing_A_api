"""Parámetros del servicio: rutas del modelo, versión y metadatos."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
MODELS_DIR = ROOT_DIR / "models"

# InferencePipeline del proyecto house_pricing_A: selecciona MODEL_FEATURES, aplica el
# modelo champion (preprocesamiento + Gradient Boosting) y devuelve SalePrice en dólares.
MODEL_PATH = MODELS_DIR / "pipeline_inferencia.joblib"

APP_TITLE = "House Pricing A API"
