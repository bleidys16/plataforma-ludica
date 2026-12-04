# Estado del proyecto

## Estado actual

Versión **1.0.0** de la plataforma lúdica del curso **Lógica y programación**, con la mecánica **Estrellas**. Están implementadas las seis historias de `specs/spec.md`:
- H1: gestión de actividades por el docente (`/api/actividades`), protegida con sesión del docente.
- H2: contenido inicial del curso (clase `ROB101`, 3 niños y 3 actividades de 5 preguntas), creado al iniciar.
- H3: ingreso del niño con código de clase, alias y avatar (`/entrar`).
- H4: pantalla de juego con retroalimentación inmediata (`/juego`) y registro de intentos.
- H5: regla de Estrellas aislada en `app/servicios/mecanica.py` (100 % = 3, 70 % a 99 % = 2, menos de 70 % = 1; mejor resultado por actividad).
- H6: reporte de progreso del docente (`/docente/reporte` y `GET /api/reporte`) con filtro por alias.
- `pytest -v` (74 pruebas) y `ruff check .` pasan sin errores. El README describe la ejecución, el despliegue y las limitaciones.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-09 | Separar las rutas HTTP de las reglas de negocio y los modelos | El plan técnico define las capas `app/rutas/`, `app/servicios/` y `app/modelos/` para mantener responsabilidades claras. |
| 2026-11-30 | Fijar umbrales de Estrellas según `specs/respuestas-cliente.md` | 100 % = 3 estrellas, 70 % a 99 % = 2 estrellas, menos de 70 % = 1 estrella; conservar el máximo por actividad. |
| 2026-11-30 | Separar esquemas Pydantic (`app/esquemas.py`) de los modelos SQLModel | Permite que FastAPI valide entradas y responda 422 antes de ejecutar las rutas y mantiene `app/modelos/` limpio. |
| 2026-11-30 | Cargar datos iniciales en `lifespan` solo si `Clase` está vacía | Garantiza que Render tenga contenido del curso tras cada despliegue sin duplicar registros al reiniciar. |
| 2026-12-03 | Aislar la mecánica en `app/servicios/mecanica.py` con los ganchos `al_registrar_intento` y `progreso` | Permite cambiar la mecánica sin modificar las rutas. |
| 2026-12-03 | Guardar la contraseña del docente con PBKDF2 y leerla de `DOCENTE_CONTRASENA` | Evita contraseñas en el código o el repositorio. |

## Limitaciones conocidas

- En Render la base de datos es SQLite en un disco temporal que se borra en cada despliegue y al reactivar el servicio; se pierden los intentos y el contenido inicial y el docente se crean de nuevo.
- `GET /api/actividades` es público y muestra las respuestas correctas.
- Los aciertos de cada intento los envía el navegador.

## Siguiente paso

Integrar en orden los pull requests de `taller-9/entrada` a `taller-9/version-1`, definir `DOCENTE_CONTRASENA` en Render, publicar la etiqueta `v1.0` y verificar cada historia en la dirección pública.
