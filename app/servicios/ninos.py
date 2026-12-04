"""Lógica de la entrada del niño: lista de la clase e ingreso con alias y avatar."""

from sqlmodel import Session, select

from app.modelos import Clase, Nino

AVATARES = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


def obtener_clase(sesion: Session, codigo: str) -> Clase | None:
    """Busca la clase por su código, sin distinguir mayúsculas de minúsculas."""
    return sesion.exec(select(Clase).where(Clase.codigo == codigo.strip().upper())).first()


def listar_ninos(sesion: Session, codigo: str) -> list[Nino] | None:
    """Devuelve los niños de la clase ordenados por id, o None si el código no existe."""
    clase = obtener_clase(sesion, codigo)
    if clase is None:
        return None
    return list(sesion.exec(select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)))


def registrar_ingreso(sesion: Session, codigo: str, nino_id: int, avatar: str) -> Nino | None:
    """Guarda el avatar del niño y lo devuelve; None si la clase o el niño no corresponden."""
    clase = obtener_clase(sesion, codigo)
    nino = sesion.get(Nino, nino_id)
    if clase is None or nino is None or nino.clase_id != clase.id:
        return None
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
