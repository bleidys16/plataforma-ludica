"""Consulta del reporte de progreso: una fila por niño con intentos, actividades y tiempo."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def reporte_de_progreso(sesion: Session, alias: str | None = None) -> list[dict]:
    """Filas del reporte ordenadas por alias; el filtro por alias no distingue mayúsculas."""
    ninos = sesion.exec(select(Nino)).all()
    if alias:
        ninos = [n for n in ninos if alias.lower() in n.alias.lower()]
    filas = []
    for nino in sorted(ninos, key=lambda n: n.alias):
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len({i.actividad_id for i in intentos}),
                "tiempo_juego_segundos": sum(i.duracion_segundos for i in intentos),
            }
        )
    return filas
