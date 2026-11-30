"""Esquemas Pydantic para validación y respuesta de la API."""

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class PreguntaEntrada(BaseModel):
    """Datos de entrada para crear o actualizar una pregunta."""

    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str = Field(min_length=1)

    @field_validator("enunciado", "respuesta_correcta")
    @classmethod
    def validar_texto_no_vacio(cls, valor: str) -> str:
        """Rechaza cadenas vacías o compuestas solo por espacios."""
        if not valor.strip():
            raise ValueError("El campo de texto no puede estar vacío.")
        return valor

    @model_validator(mode="after")
    def validar_respuesta_en_opciones(self) -> "PreguntaEntrada":
        """Verifica que la respuesta correcta exista dentro de las opciones."""
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar incluida entre las opciones.")
        return self


class PreguntaSalida(BaseModel):
    """Representación pública de una pregunta registrada."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadEntrada(BaseModel):
    """Datos de entrada para crear o actualizar una actividad completa."""

    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def validar_titulo_no_vacio(cls, valor: str) -> str:
        """Rechaza títulos vacíos o compuestos solo por espacios."""
        if not valor.strip():
            raise ValueError("El título no puede estar vacío.")
        return valor


class ActividadSalida(BaseModel):
    """Representación pública de una actividad con sus preguntas."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]
