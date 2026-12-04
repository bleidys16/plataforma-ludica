"""Fechas y hora de Colombia, que no cambia la hora durante el año (UTC-5)."""

from datetime import UTC, datetime, timedelta, timezone

ZONA_COLOMBIA = timezone(timedelta(hours=-5))


def ahora_colombia() -> datetime:
    """Hora actual de Colombia sin zona horaria, para guardar en la base de datos."""
    return datetime.now(UTC).astimezone(ZONA_COLOMBIA).replace(tzinfo=None)
