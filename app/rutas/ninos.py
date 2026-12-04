"""Rutas de la API para la entrada del niño."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel

from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import ninos as servicio_ninos

router = APIRouter(prefix="/api", tags=["Niños"])


class NinoPublico(BaseModel):
    id: int
    alias: str
    avatar: str


class IngresoEntrada(BaseModel):
    codigo: str
    nino_id: int
    avatar: Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


@router.get("/clases/{codigo}/ninos", response_model=list[NinoPublico])
def listar_ninos_de_la_clase(codigo: str, sesion: SesionDep):
    """Lista los niños de la clase con su id, alias y avatar."""
    ninos = servicio_ninos.listar_ninos(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La clase no existe")
    return ninos


@router.post("/ingreso", response_model=NinoPublico)
def ingresar(datos: IngresoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar del niño y abre su sesión."""
    nino = servicio_ninos.registrar_ingreso(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="La clase o el niño no existen"
        )
    request.session["nino_id"] = nino.id
    return nino


@router.get("/yo", response_model=NinoPublico)
def quien_soy(nino: NinoDep):
    """Devuelve el niño de la sesión."""
    return nino


@router.post("/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
