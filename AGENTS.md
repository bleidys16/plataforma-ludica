# AGENTS.md

Contexto del proyecto para los agentes de IA. Léalo antes de cualquier cambio.

## Proyecto

Plataforma web lúdica para niños de 6 a 12 años. Curso: Lógica y programación, con
retos visuales de secuencias, patrones y algoritmos sencillos: avanzar, girar y repetir.
Mecánica: Estrellas, de 1 a 3 por aciertos; se permiten reintentos para mejorar.
Roles: docente y niño. El niño entra con código de clase y avatar, sin correo.

## Stack

- Python 3.11 o superior, FastAPI y plantillas Jinja2.
- SQLModel; SQLite en desarrollo y PostgreSQL al publicar.
- pytest con TestClient y Ruff.
- GitHub Actions para CI y Render para el despliegue.

## Comandos

- Instalar: `pip install -r requirements-dev.txt`
- Ejecutar: `uvicorn app.main:app --reload`
- Pruebas: `pytest -v`
- Estilo: `ruff check .`

## Estructura

- `app/rutas/`: reciben solicitudes y llaman a servicios; sin reglas de negocio.
- `app/servicios/`: reglas de negocio, con pruebas propias.
- `app/modelos/`: tablas SQLModel.
- `app/templates/` y `app/static/`: interfaz y PWA.
- `tests/`: pruebas; `tests/aceptacion/`: criterios de la especificación.
- `app/proyecto.py`: datos del proyecto y URL pública.

## Convenciones

- Usar nombres en español, claros y completos.
- Hacer cambios pequeños, una tarea por rama, y probar antes del código.
- Al iniciar cada sesión, leer `STATE.md`.

## Qué no hacer

- No escribir claves ni contraseñas en el código; leerlas de variables de entorno.
- No instalar dependencias sin verificar que existen en pypi.org.
- No modificar ni borrar pruebas para que pasen.
- No usar datos personales reales de niños.
- No hacer commit ni push: los hace el desarrollador.

## Lecciones aprendidas

Cada vez que el agente se equivoque, escriba aquí una regla para evitar repetir el error.

- Inyectar la sesión de base de datos en las rutas con `Annotated[Session, Depends(obtener_sesion)]` en lugar de usar `Depends(...)` como valor por defecto, para cumplir la regla B008 de Ruff.
- Importar `app.modelos` dentro de `crear_tablas()` antes de llamar a `SQLModel.metadata.create_all(motor)` y declarar campos de lista como `Field(sa_column=Column(JSON))`.
- Definir las validaciones de entrada en esquemas Pydantic separados de las tablas SQLModel para que FastAPI responda `422` automáticamente y las rutas no contengan lógica de negocio.
- Verificar y revisar manualmente cada pregunta generada para niños antes de guardarla en `app/datos_iniciales.py`, asegurando una única respuesta correcta incluida literalmente en `opciones`.
- Visibilidad en CSS: una clase con `display` propio, como `.boton`, anula el atributo `hidden`; mantener la regla `[hidden] { display: none !important; }` en `estilos.css` y comprobar en el navegador que los elementos ocultos realmente se ocultan.
- Guardar las fechas como `Column(DateTime)` con `ahora_colombia()` (hora de Colombia, UTC-5, sin zona) para que las fechas y la duración de los intentos sean coherentes en todo el proyecto.
- Aislar la regla de la mecánica en `app/servicios/mecanica.py` y llamarla solo mediante los ganchos `al_registrar_intento` y `progreso`, de modo que cambiar la mecánica no obligue a tocar las rutas.
- No ejecutar `ruff check --fix` sobre `tests/`: las pruebas de aceptación son el contrato y no se editan; corregir solo el código de `app/`.
- Guardar las contraseñas con PBKDF2 y leerlas de variables de entorno (`DOCENTE_CONTRASENA`); nunca escribirlas en el código, en las capturas ni en el repositorio.
