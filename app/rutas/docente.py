"""Rutas de la API del docente: ingreso y salida."""

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio_docentes

router = APIRouter(prefix="/api/docente", tags=["Docente"])


class IngresoDocente(BaseModel):
    usuario: str
    contrasena: str


class DocentePublico(BaseModel):
    usuario: str


@router.post("/ingreso", response_model=DocentePublico)
def ingresar(datos: IngresoDocente, request: Request, sesion: SesionDep):
    """Abre la sesión del docente con usuario y contraseña."""
    docente = servicio_docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario o contraseña incorrectos"
        )
    request.session["docente_id"] = docente.id
    return docente


@router.post("/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
