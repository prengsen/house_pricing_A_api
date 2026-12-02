"""Punto de entrada: instancia de FastAPI y registro de rutas."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import predict, saludar
from app.core.config import APP_TITLE
from app.services.model import load_model


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_model()  # una sola vez al iniciar
    yield


app = FastAPI(title=APP_TITLE, lifespan=lifespan)

app.include_router(saludar.router)
app.include_router(predict.router)
