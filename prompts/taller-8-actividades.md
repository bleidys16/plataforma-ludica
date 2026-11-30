# Prompts del Taller 8: Especificación, modelo de datos y actividades del curso

Registro de los prompts utilizados en las actividades del Taller 8 para el curso **Lógica y programación** con la mecánica **Estrellas**.

---

## Actividad 1. Especificación del MVP

- **Objetivo:** Redactar `specs/spec.md` con las 6 historias de usuario del MVP (H1 a H6) y criterios Dado/Cuando/Entonces alineados con `specs/encargo.md`, `specs/ficha-mecanica.md`, `specs/dudas-encargo.md` y `specs/respuestas-cliente.md`.
- **Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen High).
- **Prompt:**
```text
## Rol
Actúa como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificación del MVP de la plataforma para el curso Lógica y programación con la mecánica Estrellas, conservando la estructura de ese archivo.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario:
  H1. El docente gestiona las actividades del curso.
  H2. La plataforma inicia con contenido del curso.
  H3. El niño entra con el código de la clase, su alias y un avatar.
  H4. El niño resuelve una actividad y sabe de inmediato si acertó.
  H5. La plataforma aplica la regla de la mecánica Estrellas.
  H6. El docente consulta el progreso de cada niño.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta. Los demás tipos de actividad del encargo van en la sección Fuera de alcance.
- Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md y la columna Supuesto.
- No agregues funcionalidades que no estén en los documentos.
- Modifica solo specs/spec.md.

## Formato de salida
Antes de escribir, muestra la lista de historias con sus criterios resumidos en una línea cada uno y espera mi aprobación.

## Ejemplo
H5. Como niño, quiero ganar estrellas según mis aciertos, para saber qué tan bien resolví la actividad.
- Dado que el niño acierta 4 de 5 preguntas (80 %), cuando termina la actividad, entonces gana 2 estrellas.
- Dado que el niño acierta 5 de 5 preguntas (100 %), cuando termina la actividad, entonces gana 3 estrellas.

## Criterio de éxito
Las seis historias tienen al menos dos criterios cada una y ningún criterio usa términos vagos como rápido, fácil o adecuado.
```
- **Resultado:** Se copió `specs/respuestas-cliente.md` desde `respuestas-cliente-estrellas.md` y se redactó `specs/spec.md` con las 6 historias (H1–H6), criterios Dado/Cuando/Entonces con los valores exactos de Estrellas (100 % = 3, 70–99 % = 2, < 70 % = 1), sección `Fuera de alcance` para cuadrícula/patrones/ordenar pasos y tabla `Dudas abiertas` con la columna `Supuesto`. No fue necesario corregir criterios después de la revisión.

---

## Actividad 2. Modelo de datos

- **Objetivo:** Crear los modelos SQLModel (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`) en `app/modelos/__init__.py`, configurar `app/db.py` (`motor`, `crear_tablas`, `obtener_sesion`), agregar `lifespan` en `app/main.py` y el diagrama entidad-relación Mermaid en `specs/plan.md`.
- **Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen High).
- **Prompt:**
```text
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿Qué bloque hace que un robot avance un paso en la cuadrícula?", opciones=["Girar", "Avanzar", "Esperar"], respuesta_correcta="Avanzar", actividad_id=1)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y el comando python -c "import app.main" termina sin errores.
```
- **Resultado:** Se implementaron las cinco tablas en `app/modelos/__init__.py`, `app/db.py`, el `lifespan` en `app/main.py` y el diagrama `erDiagram` en `specs/plan.md`. Al activar temporalmente `echo=True`, SQLAlchemy emitió las cinco sentencias `CREATE TABLE` esperadas (incluyendo `CREATE TABLE pregunta` con `opciones JSON` y `FOREIGN KEY(actividad_id) REFERENCES actividad (id)`). `ruff check .` y `pytest -v` (7/7) pasaron sin errores.

---

## Actividad 4. API de actividades

- **Objetivo:** Implementar el CRUD completo de actividades y sus preguntas en `app/esquemas.py`, `app/servicios/actividades.py` y `app/rutas/actividades.py`, registrando el router en `app/main.py` para cumplir las pruebas de aceptación de `tests/aceptacion/test_actividades.py`.
- **Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen High).
- **Prompt:**
```text
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Implementar la API de actividades de la historia H1: crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, según el contrato.

## Contexto
Lee AGENTS.md, la historia H1 de specs/spec.md, app/modelos/__init__.py, app/db.py, tests/aceptacion/conftest.py y tests/aceptacion/test_actividades.py. Las pruebas son el contrato: si el código y la prueba no coinciden, se corrige el código.
Contrato de la API:
- GET /api/actividades: 200 con la lista de actividades ordenadas por orden, cada una con sus preguntas.
- POST /api/actividades: 201 con la actividad creada, su id y el id de cada pregunta.
- GET /api/actividades/{id}: 200, o 404 si no existe.
- PUT /api/actividades/{id}: 200 y reemplaza titulo, descripcion, orden y preguntas, o 404 si no existe.
- DELETE /api/actividades/{id}: 204 y elimina también sus preguntas, o 404 si no existe.
- Responde 422 si el titulo está vacío, si hay menos de 5 preguntas, si una pregunta tiene menos de 3 o más de 4 opciones, o si la respuesta correcta no está entre las opciones.

## Restricciones
- La lógica va en app/servicios/actividades.py y las rutas en app/rutas/actividades.py, sin lógica de negocio. El router se registra en app/main.py.
- Las validaciones se declaran en esquemas de Pydantic para que FastAPI responda 422.
- El router usa tags=["Actividades"], para que /docs agrupe las operaciones en la sección Actividades.
- La sesión se recibe con Annotated[Session, Depends(obtener_sesion)], porque Ruff rechaza Depends como valor por defecto (regla B008).
- No modifiques ningún archivo de la carpeta tests.
- No agregues dependencias.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
POST /api/actividades con {"titulo": "Secuencias para el robot", "orden": 1, "preguntas": [{"enunciado": "¿Qué instrucción hace que el robot dé un paso adelante?", "opciones": ["Girar", "Avanzar", "Repetir"], "respuesta_correcta": "Avanzar"}, y cuatro preguntas más]} responde 201 con la misma actividad, su id y el id de cada pregunta.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_actividades.py, y ruff check . no reporta errores.
```
- **Resultado:** Se crearon `app/esquemas.py`, `app/servicios/actividades.py` y `app/rutas/actividades.py`, y se registró el router en `app/main.py`. Las 19 pruebas de `pytest -v` (incluidas las 12 de `tests/aceptacion/test_actividades.py`) y `ruff check .` pasaron en el primer intento sin errores.

---

## Actividad 5. Contenido inicial del curso

- **Objetivo:** Crear en `app/datos_iniciales.py` la función `cargar_datos_iniciales(sesion)` con el contenido inicial del curso **Lógica y programación** (1 clase, 3 niños ficticios y 3 actividades de 5 preguntas), llamándola en `lifespan` de `app/main.py` después de `crear_tablas()`.
- **Herramienta y modelo:** Antigravity (Gemini 4 Hydrogen High).
- **Prompt:**
```text
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de 6 a 10 años.

## Objetivo
Crear en app/datos_iniciales.py la función cargar_datos_iniciales(sesion), que carga el contenido inicial del curso Lógica y programación, y llamarla en el ciclo de vida de app/main.py después de crear_tablas().

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.

## Restricciones
- Carga una clase con un código de 6 caracteres, 3 niños con alias de animales y avatares de la lista de specs/respuestas-cliente.md, y 3 actividades de 5 preguntas cada una, con su descripción.
- Las preguntas siguen los temas y los ejemplos de specs/encargo.md, tienen 3 o 4 opciones y una sola respuesta correcta.
- Solo carga los datos si la base de datos no tiene ninguna clase, para que al ejecutarla dos veces no se duplique nada.
- Todos los datos son ficticios y los alias no son nombres de personas.
- No modifiques ningún archivo de la carpeta tests.

## Formato de salida
Antes de escribir código, muestra los títulos de las 3 actividades y sus 15 preguntas con sus opciones y la respuesta correcta, y espera mi aprobación.

## Ejemplo
Actividad 1: «Secuencias para el robot». Pregunta: «¿Qué instrucción hace que el robot dé un paso hacia adelante en la cuadrícula?». Opciones: Girar, Avanzar, Esperar. Respuesta correcta: Avanzar.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_datos_iniciales.py, y ruff check . no reporta errores.
```
- **Resultado:** Se generó la tabla de revisión pedagógica de las 15 preguntas (aprobadas sin correcciones), se implementó `app/datos_iniciales.py` y se integró en `app/main.py`. Las 21 pruebas de `pytest -v` y `ruff check .` pasaron sin errores, y al reiniciar el servidor sobre la misma base `plataforma.db` se mantuvo exactamente el total de 3 actividades (idempotencia verificada).
