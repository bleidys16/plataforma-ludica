"""Reglas de negocio para gestionar actividades y sus preguntas."""

from sqlmodel import Session, select

from app.esquemas import ActividadEntrada, ActividadSalida, PreguntaEntrada, PreguntaSalida
from app.modelos import Actividad, Pregunta


def _preguntas_de_actividad(sesion: Session, actividad_id: int) -> list[Pregunta]:
    """Obtiene las preguntas asociadas a una actividad ordenadas por su identificador."""
    consulta = (
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    )
    return list(sesion.exec(consulta).all())


def _construir_salida(sesion: Session, actividad: Actividad) -> ActividadSalida:
    """Construye el esquema de salida de una actividad incluyendo sus preguntas."""
    preguntas = _preguntas_de_actividad(sesion, actividad.id)
    return ActividadSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[PreguntaSalida.model_validate(p) for p in preguntas],
    )


def _crear_preguntas(
    sesion: Session, actividad_id: int, preguntas: list[PreguntaEntrada]
) -> None:
    """Inserta en la sesión las preguntas asociadas a una actividad."""
    for item in preguntas:
        sesion.add(
            Pregunta(
                enunciado=item.enunciado,
                opciones=list(item.opciones),
                respuesta_correcta=item.respuesta_correcta,
                actividad_id=actividad_id,
            )
        )


def listar_actividades(sesion: Session) -> list[ActividadSalida]:
    """Devuelve todas las actividades ordenadas por el campo orden."""
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden, Actividad.id)).all()
    return [_construir_salida(sesion, actividad) for actividad in actividades]


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> ActividadSalida:
    """Crea una actividad junto con sus preguntas y la persiste en la base de datos."""
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()
    _crear_preguntas(sesion, actividad.id, datos.preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    return _construir_salida(sesion, actividad)


def obtener_actividad(sesion: Session, actividad_id: int) -> ActividadSalida | None:
    """Consulta una actividad por su identificador, o devuelve None si no existe."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return _construir_salida(sesion, actividad)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> ActividadSalida | None:
    """Reemplaza los datos y las preguntas de una actividad existente."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    sesion.add(actividad)

    for pregunta_anterior in _preguntas_de_actividad(sesion, actividad_id):
        sesion.delete(pregunta_anterior)
    sesion.flush()

    _crear_preguntas(sesion, actividad_id, datos.preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    return _construir_salida(sesion, actividad)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina una actividad y todas sus preguntas asociadas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    for pregunta in _preguntas_de_actividad(sesion, actividad_id):
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
