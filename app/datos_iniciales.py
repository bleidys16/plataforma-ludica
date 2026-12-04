"""Carga inicial idempotente del curso Lógica y programación."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

NINOS_INICIALES = [
    ("Colibrí Veloz", "colibri"),
    ("Jaguar Curioso", "jaguar"),
    ("Búho Sabio", "buho"),
]

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Secuencias para el robot",
        "descripcion": (
            "Ayuda al robot a llegar hasta la estrella usando instrucciones de "
            "avanzar y girar paso a paso."
        ),
        "orden": 1,
        "preguntas": [
            {
                "enunciado": (
                    "¿Qué instrucción hace que el robot dé un paso hacia adelante "
                    "en la cuadrícula?"
                ),
                "opciones": ["Girar", "Avanzar", "Esperar"],
                "respuesta_correcta": "Avanzar",
            },
            {
                "enunciado": (
                    "Si el robot necesita mirar hacia otro camino sin cambiar de casilla, "
                    "¿qué instrucción debe usar?"
                ),
                "opciones": ["Girar", "Avanzar", "Saltar"],
                "respuesta_correcta": "Girar",
            },
            {
                "enunciado": (
                    "El robot quiere llegar a una estrella que está 3 casillas adelante "
                    "en línea recta. ¿Qué secuencia lo lleva allí?"
                ),
                "opciones": [
                    "Avanzar, Girar, Avanzar",
                    "Avanzar, Avanzar, Avanzar",
                    "Girar, Girar, Girar",
                ],
                "respuesta_correcta": "Avanzar, Avanzar, Avanzar",
            },
            {
                "enunciado": (
                    "Si das las instrucciones en el orden equivocado, "
                    "¿qué le pasa al robot?"
                ),
                "opciones": [
                    "Llega a un lugar distinto al esperado",
                    "Cambia de color automáticamente",
                    "Se vuelve más rápido",
                ],
                "respuesta_correcta": "Llega a un lugar distinto al esperado",
            },
            {
                "enunciado": (
                    "Para llegar a una estrella que está 1 paso adelante y luego 1 paso "
                    "a la derecha, ¿qué orden de pasos funciona?"
                ),
                "opciones": [
                    "Girar a la derecha, Avanzar",
                    "Avanzar, Girar a la derecha, Avanzar",
                    "Avanzar, Avanzar, Girar a la derecha",
                ],
                "respuesta_correcta": "Avanzar, Girar a la derecha, Avanzar",
            },
        ],
    },
    {
        "titulo": "Patrones y repeticiones",
        "descripcion": (
            "Descubre qué figura sigue en cada serie y usa el bloque repetir "
            "para ahorrar instrucciones."
        ),
        "orden": 2,
        "preguntas": [
            {
                "enunciado": (
                    "Completa el patrón: círculo, cuadrado, círculo, cuadrado, "
                    "¿qué figura sigue?"
                ),
                "opciones": ["Triángulo", "Círculo", "Estrella"],
                "respuesta_correcta": "Círculo",
            },
            {
                "enunciado": (
                    "Completa el patrón: rojo, azul, rojo, azul, rojo, ¿qué color sigue?"
                ),
                "opciones": ["Verde", "Rojo", "Azul"],
                "respuesta_correcta": "Azul",
            },
            {
                "enunciado": (
                    "Completa la serie de flechas: arriba, derecha, arriba, derecha, "
                    "¿qué flecha sigue?"
                ),
                "opciones": ["Arriba", "Abajo", "Izquierda"],
                "respuesta_correcta": "Arriba",
            },
            {
                "enunciado": (
                    "¿Para qué sirve la instrucción «repetir» cuando programamos al robot?"
                ),
                "opciones": [
                    "Para apagar la pantalla del robot",
                    "Para hacer una misma acción varias veces sin escribirla tantas veces",
                    "Para borrar todas las instrucciones",
                ],
                "respuesta_correcta": (
                    "Para hacer una misma acción varias veces sin escribirla tantas veces"
                ),
            },
            {
                "enunciado": (
                    "Si el robot debe avanzar 4 veces seguidas, "
                    "¿cómo se escribe usando «repetir»?"
                ),
                "opciones": [
                    "Repetir 4 veces: Avanzar",
                    "Repetir 2 veces: Girar",
                    "Avanzar 1 vez y detenerse",
                ],
                "respuesta_correcta": "Repetir 4 veces: Avanzar",
            },
        ],
    },
    {
        "titulo": "Ordenar pasos de un algoritmo",
        "descripcion": (
            "Organiza en el orden correcto las acciones de la vida diaria "
            "como si fueran un algoritmo."
        ),
        "orden": 3,
        "preguntas": [
            {
                "enunciado": "¿Qué es un algoritmo en programación?",
                "opciones": [
                    "Una lista ordenada de pasos para resolver un problema",
                    "Un cable que conecta el robot",
                    "Una imagen sin movimiento",
                ],
                "respuesta_correcta": (
                    "Una lista ordenada de pasos para resolver un problema"
                ),
            },
            {
                "enunciado": "Para lavarse las manos, ¿qué paso va primero?",
                "opciones": [
                    "Secarse las manos con la toalla",
                    "Abrir la llave y mojarse las manos",
                    "Cerrar la llave y salir del baño",
                ],
                "respuesta_correcta": "Abrir la llave y mojarse las manos",
            },
            {
                "enunciado": (
                    "Después de enjabonarse bien las manos, ¿qué paso sigue antes de secarse?"
                ),
                "opciones": [
                    "Enjuagarse con agua para quitar el jabón",
                    "Ponerse los zapatos",
                    "Guardarse el jabón en el bolsillo",
                ],
                "respuesta_correcta": "Enjuagarse con agua para quitar el jabón",
            },
            {
                "enunciado": (
                    "Si quieres preparar un sándwich, ¿qué debes hacer antes de "
                    "poner el queso encima?"
                ),
                "opciones": [
                    "Comerte el plato vacío",
                    "Tomar una rebanada de pan",
                    "Lavar la mochila",
                ],
                "respuesta_correcta": "Tomar una rebanada de pan",
            },
            {
                "enunciado": (
                    "Si el robot está bloqueado frente a una pared, "
                    "¿qué paso debe hacer antes de avanzar hacia otro lado?"
                ),
                "opciones": [
                    "Girar hacia un camino libre",
                    "Avanzar contra la pared",
                    "Cerrar los ojos",
                ],
                "respuesta_correcta": "Girar hacia un camino libre",
            },
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga 1 clase, 3 niños y 3 actividades iniciales si aún no existen clases."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Robótica Inicial 1", codigo="ROB101")
    sesion.add(clase)
    sesion.flush()

    for alias, avatar in NINOS_INICIALES:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))

    for datos_actividad in ACTIVIDADES_INICIALES:
        actividad = Actividad(
            titulo=datos_actividad["titulo"],
            descripcion=datos_actividad["descripcion"],
            orden=datos_actividad["orden"],
        )
        sesion.add(actividad)
        sesion.flush()

        for datos_pregunta in datos_actividad["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=datos_pregunta["enunciado"],
                    opciones=list(datos_pregunta["opciones"]),
                    respuesta_correcta=datos_pregunta["respuesta_correcta"],
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el docente con la contraseña de DOCENTE_CONTRASENA si no hay ningún docente."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena or sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)
