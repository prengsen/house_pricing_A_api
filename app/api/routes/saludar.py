"""Endpoint de ejemplo: devuelve un saludo con el nombre recibido en el body."""

from fastapi import APIRouter

from app.schemas.saludo import SaludoRequest, SaludoResponse

router = APIRouter()


@router.post("/saludar", response_model=SaludoResponse)
def saludar(solicitud: SaludoRequest) -> SaludoResponse:
    """Recibe {"name": ...} y responde {"mensaje": "Hola <name>, un saludo"}."""
    return SaludoResponse(mensaje=f"Hola {solicitud.name}, un saludo")
