"""Rutas de la API del juego: preguntas, retroalimentación inmediata e intentos."""

from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, model_validator

from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import juego as servicio_juego
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Juego"])


class PreguntaParaJugar(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadParaJugar(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaParaJugar]


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RespuestaSalida(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: Annotated[int, Field(ge=0)]
    total: Annotated[int, Field(ge=1)]
    duracion_segundos: Annotated[int, Field(ge=0)]

    @model_validator(mode="after")
    def aciertos_no_superan_el_total(self):
        if self.aciertos > self.total:
            raise ValueError("aciertos no puede ser mayor que total")
        return self


class IntentoSalida(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: int
    estrellas: int
    fecha: datetime


@router.get("/actividades/{actividad_id}/jugar", response_model=ActividadParaJugar)
def jugar(actividad_id: int, _nino: NinoDep, sesion: SesionDep):
    """Entrega la actividad con sus preguntas, sin la respuesta correcta."""
    actividad = servicio_juego.preparar_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La actividad no existe")
    return actividad


@router.post("/actividades/{actividad_id}/respuestas", response_model=RespuestaSalida)
def responder(actividad_id: int, datos: RespuestaEntrada, _nino: NinoDep, sesion: SesionDep):
    """Indica si la respuesta es correcta y cuál era la correcta."""
    resultado = servicio_juego.revisar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="La pregunta no es de esa actividad"
        )
    return resultado


@router.post("/intentos", response_model=IntentoSalida, status_code=status.HTTP_201_CREATED)
def crear_intento(datos: IntentoEntrada, nino: NinoDep, sesion: SesionDep):
    """Guarda el intento del niño de la sesión."""
    intento = servicio_juego.registrar_intento(
        sesion,
        nino.id,
        datos.actividad_id,
        datos.aciertos,
        datos.total,
        datos.duracion_segundos,
    )
    if intento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La actividad no existe")
    mecanica.al_registrar_intento(sesion, nino.id)
    intento["estrellas"] = mecanica.estrellas_por_intento(intento["aciertos"], intento["total"])
    return intento


@router.get("/progreso")
def ver_progreso(nino: NinoDep, sesion: SesionDep):
    """Estado de la mecánica del niño de la sesión."""
    return mecanica.progreso(sesion, nino.id)
