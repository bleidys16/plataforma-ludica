# Plataforma lúdica: Lógica y programación

## Descripción

Plataforma web lúdica desarrollada para el curso **Lógica y programación**. Está dirigida a niños de 6 a 12 años, que practican secuencias, patrones y algoritmos sencillos mediante retos visuales, y a su docente, que gestiona las actividades y consulta el progreso del grupo.

La mecánica asignada es **Estrellas**: cada actividad otorga de 1 a 3 estrellas según el porcentaje de aciertos (100 % equivale a 3 estrellas, de 70 % a 99 % a 2 estrellas y menos de 70 % a 1 estrella). Para cada actividad se conserva el mejor resultado, de modo que repetirla permite mejorar sin perder lo ya logrado. La regla completa se encuentra en [`specs/contrato-mecanica.md`](specs/contrato-mecanica.md).

- **Aprendiz:** Bleidys Paola Larios Torregrosa
- **Curso:** Lógica y programación
- **Mecánica:** Estrellas
- **Versión:** 1.0.0

## Funcionalidades

- **H1.** El docente crea, consulta, modifica y elimina las actividades del curso, previo ingreso con su contraseña.
- **H2.** La plataforma inicia con contenido del curso: una clase, tres niños con alias y avatar, y tres actividades de cinco preguntas.
- **H3.** El niño entra con el código de la clase, elige su alias y su avatar.
- **H4.** El niño resuelve una actividad y sabe de inmediato si acertó.
- **H5.** La plataforma aplica la regla de la mecánica Estrellas y muestra el progreso del niño.
- **H6.** El docente consulta, por cada niño, los intentos, las actividades completadas y el tiempo de juego, con un filtro por alias.

La especificación completa, con los criterios de aceptación, se encuentra en [`specs/spec.md`](specs/spec.md).

## Requisitos

- Python 3.13, versión usada en la integración continua.
- pip, incluido con Python.
- Git, para clonar el repositorio.
- Las dependencias de ejecución se declaran en `requirements.txt` y las de desarrollo en `requirements-dev.txt`.

## Ejecución local

Clonar el repositorio y entrar en su carpeta:

```bash
git clone https://github.com/bleidys16/plataforma-ludica.git
cd plataforma-ludica
```

Crear y activar el entorno virtual en PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
pip install -r requirements-dev.txt
```

Definir la clave de las sesiones y la contraseña del docente. Los valores entre corchetes son de ejemplo y deben sustituirse por valores propios:

```powershell
$env:SECRET_KEY = "[clave secreta]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

La clave puede generarse con `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Si `SECRET_KEY` no se define, se genera una clave distinta en cada inicio y las sesiones abiertas se pierden al reiniciar. Si no hay ningún docente registrado, al iniciar se crea el usuario `docente` con la contraseña indicada en `DOCENTE_CONTRASENA`.

Iniciar el servidor:

```powershell
uvicorn app.main:app --reload
```

La aplicación queda disponible en http://127.0.0.1:8000 y la documentación de la API en http://127.0.0.1:8000/docs. El docente ingresa en `/docente/ingreso` y el niño en `/entrar`. En Linux o macOS, el entorno virtual se crea con `python3 -m venv .venv`, se activa con `source .venv/bin/activate` y las variables se definen con `export`.

## Pruebas

Ejecutar las pruebas automatizadas:

```bash
python -m pytest -v
```

Revisar el estilo del código con Ruff:

```bash
ruff check .
```

## Despliegue

La aplicación se publica en [Render](https://render.com) como servicio web de Python, configurado en `render.yaml`: instala las dependencias con `pip install -r requirements.txt`, inicia `uvicorn`, usa `/salud` como comprobación de estado y genera automáticamente el valor de `SECRET_KEY`.

Antes del primer uso debe definirse en el servicio de Render la variable de entorno `DOCENTE_CONTRASENA` con el valor `[contraseña del docente]`. Sin ella, no se crea el usuario docente al iniciar.

El flujo de integración continua está en `.github/workflows/ci.yml`. En cada cambio, GitHub Actions instala las dependencias, ejecuta Ruff y las pruebas, y comprueba que la aplicación arranca. Render despliega de forma automática solo cuando esas comprobaciones pasan (`autoDeployTrigger: checksPass`).

## Dirección pública

https://plataforma-ludica-xe2a.onrender.com

## Limitaciones conocidas

- En Render, la base de datos es SQLite en un disco temporal. En el plan gratuito, ese disco se borra con cada despliegue y al reactivar el servicio tras una suspensión por inactividad. Con él se pierden los intentos registrados; el contenido inicial y el usuario docente se crean de nuevo al iniciar.
- `GET /api/actividades` es público y muestra las respuestas correctas de las preguntas.
- Los aciertos de cada intento los envía el navegador, de modo que un usuario con conocimientos técnicos podría alterarlos.
