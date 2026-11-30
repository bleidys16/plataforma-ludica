# Estado del proyecto

## Estado actual

Implementado el MVP inicial del curso **Lógica y programación** con mecánica **Estrellas** en la rama `taller-8/actividades`:
- Especificación completa del MVP (`specs/spec.md`) con las 6 historias (H1–H6) y respuestas oficiales del cliente (`specs/respuestas-cliente.md`).
- Modelo de datos SQLModel (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`) en `app/modelos/__init__.py`, motor y sesiones en `app/db.py`, y diagrama ER en `specs/plan.md`.
- API CRUD de actividades (`/api/actividades`) con validaciones Pydantic (422) en `app/esquemas.py`, servicio en `app/servicios/actividades.py` y rutas en `app/rutas/actividades.py`.
- Carga inicial idempotente en `app/datos_iniciales.py` (1 clase `ROB101`, 3 niños con alias de animales y avatares oficiales, 3 actividades de 5 preguntas cada una) ejecutada en `lifespan` de `app/main.py`.
- Todas las pruebas (`pytest -v`: 21/21, incluidas las pruebas de aceptación de actividades y carga inicial) y `ruff check .` pasan sin errores.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-09 | Separar las rutas HTTP de las reglas de negocio y los modelos | El plan técnico define las capas `app/rutas/`, `app/servicios/` y `app/modelos/` para mantener responsabilidades claras. |
| 2026-11-30 | Fijar umbrales de Estrellas según `specs/respuestas-cliente.md` | 100 % = 3 estrellas, 70 % a 99 % = 2 estrellas, menos de 70 % = 1 estrella; conservar el máximo por actividad. |
| 2026-11-30 | Separar esquemas Pydantic (`app/esquemas.py`) de los modelos SQLModel | Permite que FastAPI valide entradas y responda 422 antes de ejecutar las rutas y mantiene `app/modelos/` limpio. |
| 2026-11-30 | Cargar datos iniciales en `lifespan` solo si `Clase` está vacía | Garantiza que Render tenga contenido del curso tras cada despliegue sin duplicar registros al reiniciar. |

## Siguiente paso

Integrar el pull request de `taller-8/actividades` hacia `main`, verificar el CI en GitHub Actions y el despliegue en Render (`/api/actividades` y `/docs`), publicar la etiqueta `taller-8` y continuar en el taller 9 con el juego del niño, el registro de intentos, el cálculo de estrellas y las métricas del docente.
