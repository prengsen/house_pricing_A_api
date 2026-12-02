"""Esquemas del endpoint de ejemplo /saludar."""

from pydantic import BaseModel


class SaludoRequest(BaseModel):
    """Cuerpo de la solicitud: nombre de la persona a saludar."""

    name: str


class SaludoResponse(BaseModel):
    """Respuesta con el saludo."""

    mensaje: str
