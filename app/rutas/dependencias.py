"""Dependencias compartidas de las rutas: sesión de base de datos y niño de la sesión."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Devuelve el niño que entró; responde 401 si la sesión no tiene un niño."""
    nino_id = request.session.get("nino_id")
    nino = sesion.get(Nino, nino_id) if nino_id is not None else None
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Debe entrar con el código de la clase"
        )
    return nino


NinoDep = Annotated[Nino, Depends(nino_actual)]


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    """Devuelve el docente de la sesión; responde 401 si no hay docente."""
    docente_id = request.session.get("docente_id")
    docente = sesion.get(Docente, docente_id) if docente_id is not None else None
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Debe ingresar como docente"
        )
    return docente


DocenteDep = Annotated[Docente, Depends(docente_actual)]
