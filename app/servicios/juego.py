"""Lógica del juego: preguntas sin respuesta, revisión en el servidor y registro del intento."""

from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia


def preparar_actividad(sesion: Session, actividad_id: int) -> dict | None:
    """Arma la actividad para jugar: cada pregunta solo con id, enunciado y opciones."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "preguntas": [
            {"id": p.id, "enunciado": p.enunciado, "opciones": list(p.opciones)} for p in preguntas
        ],
    }


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> dict | None:
    """Revisa la respuesta en el servidor; None si la pregunta no es de esa actividad."""
    pregunta = sesion.get(Pregunta, pregunta_id)
    if pregunta is None or pregunta.actividad_id != actividad_id:
        return None
    return {
        "correcta": respuesta == pregunta.respuesta_correcta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(
    sesion: Session,
    nino_id: int,
    actividad_id: int,
    aciertos: int,
    total: int,
    duracion_segundos: int,
) -> dict | None:
    """Guarda el intento del niño con la fecha de Colombia; None si la actividad no existe."""
    if sesion.get(Actividad, actividad_id) is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=actividad_id,
        aciertos=aciertos,
        total=total,
        duracion_segundos=duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return {
        "id": intento.id,
        "actividad_id": intento.actividad_id,
        "aciertos": intento.aciertos,
        "total": intento.total,
        "porcentaje": round(intento.aciertos * 100 / intento.total),
        "fecha": intento.fecha,
    }
