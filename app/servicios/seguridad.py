"""Hash de contraseñas con PBKDF2-SHA256 de la biblioteca estándar."""

import hashlib
import hmac
import secrets

ITERACIONES = 600_000
ALGORITMO = "pbkdf2_sha256"


def _calcular(contrasena: str, sal: bytes, iteraciones: int) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", contrasena.encode("utf-8"), sal, iteraciones)


def generar_hash(contrasena: str) -> str:
    """Devuelve pbkdf2_sha256$iteraciones$sal$hash, con una sal nueva en cada llamada."""
    sal = secrets.token_bytes(16)
    resultado = _calcular(contrasena, sal, ITERACIONES)
    return f"{ALGORITMO}${ITERACIONES}${sal.hex()}${resultado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Compara la contraseña escrita con el hash guardado, sin revelar dónde difieren."""
    try:
        algoritmo, iteraciones, sal, esperado = hash_guardado.split("$")
        if algoritmo != ALGORITMO:
            return False
        calculado = _calcular(contrasena, bytes.fromhex(sal), int(iteraciones))
        return hmac.compare_digest(calculado, bytes.fromhex(esperado))
    except ValueError:
        return False
