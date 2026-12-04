"""Rutas de la API del docente: ingreso y salida."""

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios import docentes as servicio_docentes
from app.servicios import reporte as servicio_reporte

router = APIRouter(prefix="/api/docente", tags=["Docente"])
router_reporte = APIRouter(prefix="/api", tags=["Docente"])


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


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


@router_reporte.get("/reporte", response_model=list[FilaReporte])
def ver_reporte(_docente: DocenteDep, sesion: SesionDep, alias: str | None = None):
    """Reporte de progreso por niño, con filtro opcional por alias."""
    return servicio_reporte.reporte_de_progreso(sesion, alias)
