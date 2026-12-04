"""Modelos de datos con SQLModel para la plataforma lúdica."""

from datetime import datetime

from sqlalchemy import JSON, Column, DateTime
from sqlmodel import Field, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    """Grupo escolar al que pertenecen los niños, identificado por un código de 6 caracteres."""

    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(max_length=6, unique=True)


class Nino(SQLModel, table=True):
    """Estudiante participante sin correo electrónico, identificado por alias y avatar."""

    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")


class Actividad(SQLModel, table=True):
    """Actividad del curso con su orden y colección de preguntas."""

    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = ""
    orden: int


class Pregunta(SQLModel, table=True):
    """Pregunta de selección única perteneciente a una actividad."""

    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")


class Intento(SQLModel, table=True):
    """Registro de un intento completado por un niño en una actividad."""

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    fecha: datetime = Field(default_factory=ahora_colombia, sa_column=Column(DateTime))


class Docente(SQLModel, table=True):
    """Usuario que gestiona las actividades; solo se guarda el hash de su contraseña."""

    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True)
    hash_contrasena: str
