"""Regla de la mecánica Estrellas: 3 estrellas con 100 %, 2 de 70 % a 99 % y 1 con menos de 70 %.

Las funciones no dependen de FastAPI: reciben la sesión de base de datos y el id del niño.
"""

from sqlmodel import Session, select

from app.modelos import Intento

UMBRAL_DOS_ESTRELLAS = 70


def estrellas_por_intento(aciertos: int, total: int) -> int:
    """Estrellas de un intento según su porcentaje de aciertos; siempre al menos 1."""
    porcentaje = aciertos * 100 / total
    if porcentaje == 100:
        return 3
    if porcentaje >= UMBRAL_DOS_ESTRELLAS:
        return 2
    return 1


def estrellas_por_actividad(sesion: Session, nino_id: int) -> dict[int, int]:
    """Mejor resultado en estrellas del niño en cada actividad que ha jugado."""
    mejores: dict[int, int] = {}
    for intento in sesion.exec(select(Intento).where(Intento.nino_id == nino_id)):
        estrellas = estrellas_por_intento(intento.aciertos, intento.total)
        mejores[intento.actividad_id] = max(estrellas, mejores.get(intento.actividad_id, 0))
    return mejores


def total_estrellas(sesion: Session, nino_id: int) -> int:
    """Suma de las mejores estrellas de cada actividad."""
    return sum(estrellas_por_actividad(sesion, nino_id).values())


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Estrellas se calcula a partir de los intentos: no hay nada que guardar."""


def progreso(sesion: Session, nino_id: int) -> dict:
    """Estado de la mecánica para el niño, con el id de cada actividad como texto."""
    por_actividad = estrellas_por_actividad(sesion, nino_id)
    return {
        "estrellas": {str(actividad_id): n for actividad_id, n in por_actividad.items()},
        "total": sum(por_actividad.values()),
    }
