# Especificación del MVP

## Contexto

Proyecto de Bleidys Paola Larios Torregrosa para el curso **Lógica y programación** con la mecánica **Estrellas**.
La plataforma está dirigida a niños de 6 a 12 años y pertenece a una academia de robótica educativa. En el MVP, todas las actividades consisten en grupos de preguntas con un mínimo de 5 preguntas por actividad, de 3 a 4 opciones por pregunta y una sola respuesta correcta. El docente gestiona las actividades y consulta el progreso de cada niño; el niño participa escribiendo un código de clase de 6 caracteres, eligiendo su alias de la lista de la clase y seleccionando uno de los 6 avatares (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), sin correo electrónico ni contraseña.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, para mantener actualizado el contenido del curso Lógica y programación.

**Criterios de aceptación**

- **Dado** que el docente envía una actividad con título no vacío, un entero `orden` desde 1 y al menos 5 preguntas (cada una con enunciado, de 3 a 4 opciones y `respuesta_correcta` incluida en las opciones), **cuando** la crea en la plataforma, **entonces** la plataforma la guarda y responde con el identificador de la actividad y el identificador de cada pregunta.
- **Dado** que existen actividades registradas con distintos valores de `orden`, **cuando** el docente consulta la lista, una actividad específica, la actualiza o la elimina, **entonces** obtiene las actividades ordenadas por `orden`, reemplaza título, descripción, orden y preguntas al actualizar, o elimina la actividad junto con todas sus preguntas al borrarla.
- **Dado** que el docente envía una actividad con título vacío, con menos de 5 preguntas, con una pregunta que tiene menos de 3 o más de 4 opciones, o con una `respuesta_correcta` que no pertenece a sus opciones, **cuando** intenta crearla o actualizarla, **entonces** la plataforma rechaza la solicitud con error de validación (código 422) sin guardar cambios.

### H2. La plataforma inicia con contenido del curso

Como docente, quiero que la plataforma cargue automáticamente un conjunto inicial de datos cuando la base de datos está vacía, para contar con actividades y estudiantes de ejemplo desde el primer arranque.

**Criterios de aceptación**

- **Dado** que la base de datos no tiene ninguna clase registrada, **cuando** la aplicación inicia, **entonces** inserta 1 clase de ejemplo con un código de 6 caracteres, 3 niños ficticios con alias y avatares de la lista oficial (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), y 3 actividades del curso con al menos 5 preguntas cada una (de 3 a 4 opciones y una respuesta correcta).
- **Dado** que la base de datos ya contiene al menos 1 clase registrada, **cuando** la aplicación vuelve a iniciar o se ejecuta de nuevo la carga inicial, **entonces** no inserta registros nuevos ni duplica clases, niños ni actividades.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero ingresar con el código de mi clase, elegir mi alias y seleccionar un avatar, para iniciar las actividades sin usar correo electrónico ni datos personales.

**Criterios de aceptación**

- **Dado** que existe una clase con un código de 6 caracteres y niños asociados, **cuando** el niño escribe el código de la clase, **entonces** la plataforma muestra únicamente la lista de alias de los niños registrados en esa clase, sin solicitar ni mostrar correos electrónicos.
- **Dado** que el niño selecciona su alias en la lista de la clase y elige uno de los 6 avatares válidos (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), **cuando** confirma su entrada, **entonces** queda identificado en la sesión con ese alias y ese avatar guardados.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero responder cada pregunta de una actividad y conocer al instante si mi elección fue correcta, para aprender mientras resuelvo el reto y registrar mi intento al finalizar.

**Criterios de aceptación**

- **Dado** que el niño está resolviendo una actividad de al menos 5 preguntas con 3 o 4 opciones cada una, **cuando** selecciona una opción para la pregunta actual, **entonces** la plataforma muestra de inmediato si la respuesta fue correcta o incorrecta.
- **Dado** que el niño responde todas las preguntas de la actividad, **cuando** termina la última pregunta, **entonces** la plataforma crea 1 registro de intento con la cantidad de aciertos, el total de preguntas, la duración en segundos y la fecha y hora de finalización.

### H5. La plataforma aplica la regla de la mecánica Estrellas

Como niño, quiero recibir de 1 a 3 estrellas según mi porcentaje de aciertos y conservar mi mejor puntuación al repetir una actividad, para saber qué tan bien resolví el reto y mejorar mi total acumulado.

**Criterios de aceptación**

- **Dado** que el niño termina una actividad completa con el 100 % de aciertos (por ejemplo, 5 de 5), **cuando** la plataforma calcula su puntuación, **entonces** el intento obtiene 3 estrellas.
- **Dado** que el niño termina una actividad completa con un porcentaje de aciertos entre el 70 % y el 99 % (por ejemplo, 4 de 5 = 80 %), **cuando** la plataforma calcula su puntuación, **entonces** el intento obtiene 2 estrellas.
- **Dado** que el niño termina una actividad completa con menos del 70 % de aciertos (por ejemplo, 3 de 5 = 60 % o 0 de 5 = 0 %), **cuando** la plataforma calcula su puntuación, **entonces** el intento obtiene 1 estrella, garantizando siempre al menos 1 estrella al terminar la actividad.
- **Dado** que el niño repite una actividad en la que ya registró un intento previo, **cuando** finaliza el nuevo intento, **entonces** se conserva el mejor resultado (el máximo de estrellas obtenido en esa actividad) y su total de estrellas se calcula sumando únicamente las mejores estrellas de cada actividad distinta.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar las estrellas obtenidas, las actividades completadas y el tiempo de juego de cada niño, para identificar qué actividades se repiten más y qué temas requieren refuerzo.

**Criterios de aceptación**

- **Dado** que los niños han registrado intentos completos, **cuando** el docente consulta el progreso de la clase, **entonces** observa por cada niño sus mejores estrellas en cada actividad, su total acumulado de estrellas, la cantidad de actividades completadas contadas sin repetir y su tiempo de juego total como la suma de `duracion_segundos` de sus intentos.
- **Dado** que una actividad ha sido completada múltiples veces por los niños, **cuando** el docente revisa el resumen de actividades, **entonces** consulta qué actividades tienen mayor cantidad de intentos y repeticiones sin exponer correos ni nombres reales de menores.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | Crear, listar en orden, consultar, actualizar y eliminar actividades con al menos 5 preguntas válidas. | H1 |
| RF2 | Cargar de forma idempotente 1 clase, 3 niños ficticios y 3 actividades iniciales cuando no hay clases. | H2 |
| RF3 | Permitir el ingreso del niño mediante código de clase de 6 caracteres, alias y uno de los 6 avatares oficiales. | H3 |
| RF4 | Evaluar cada pregunta al instante y registrar cada intento completo con aciertos, total, duración en segundos y fecha. | H4 |
| RF5 | Calcular estrellas por intento según porcentaje de aciertos (100 %: 3; 70 % a 99 %: 2; < 70 %: 1), conservar la mejor por actividad y sumar totales. | H5 |
| RF6 | Calcular métricas del docente: mejores estrellas por actividad, actividades completadas sin repetir, repeticiones y tiempo total de juego. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Separar rutas HTTP (`app/rutas/`), reglas de negocio (`app/servicios/`) y modelos (`app/modelos/`). | Revisión de código y pruebas de aceptación |
| RNF2 | No almacenar correos electrónicos ni datos personales reales de niños. | Revisión de `app/modelos/__init__.py` y `app/datos_iniciales.py` |
| RNF3 | Validar entradas de actividades e intentos mediante esquemas Pydantic (código 422). | Pruebas automatizadas en `tests/aceptacion/` |
| RNF4 | Mantener la carga inicial idempotente ante reinicios en Render. | `tests/aceptacion/test_datos_iniciales.py` |

## Casos límite

- Actividad con título vacío, menos de 5 preguntas, pregunta con menos de 3 o más de 4 opciones, o respuesta correcta fuera de las opciones debe responder 422.
- Consultar, actualizar o eliminar una actividad inexistente debe responder 404.
- Un intento finalizado con 0 aciertos (0 %) otorga 1 estrella.
- Repetir una actividad con menor puntaje que un intento previo no reduce la mejor puntuación ni el total de estrellas del niño.
- Completar 3 veces la misma actividad cuenta como 1 actividad completada sin repetir en las métricas del docente, aunque sume la duración de los 3 intentos al tiempo de juego.
- Un niño sin intentos registrados tiene 0 estrellas totales, 0 actividades completadas y 0 segundos de juego.

## Fuera de alcance

- Retos interactivos distintos de preguntas con 3 o 4 opciones y una respuesta correcta mencionados en `specs/encargo.md`: tablero de cuadrícula con instrucciones visuales (`avanzar`, `girar`, `repetir`), completar patrones gráficos y ordenar pasos arrastrando elementos.
- Medición de uso de menos instrucciones entre intentos en retos de cuadrícula.
- Autenticación completa con contraseñas para docentes o cuentas con correo electrónico para niños.
- Conexión o exportación directa hacia robots físicos en el aula.

## Criterios de terminado

- Todas las pruebas en `tests/` y `tests/aceptacion/` pasan con `pytest -v`.
- `ruff check .` finaliza sin errores.
- El código respeta la separación en `app/modelos/`, `app/servicios/` y `app/rutas/`.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Cómo quiere que el docente consulte el uso de menos instrucciones por intento? (Duda 3 parcial) | Cuando existan retos de cuadrícula fuera del MVP, el docente verá una tabla por niño y reto con los intentos y las instrucciones usadas en cada intento. |
| ¿Qué condiciones determinan que un reto se considere «resuelto» frente a «completado» para el docente? (Duda 5) | Todo intento finalizado da al menos 1 estrella y cuenta como actividad completada; el reto se considera resuelto sin errores cuando alcanza 100 % (3 estrellas). |
| ¿Cómo se determina el uso de instrucciones para saber si los niños usan menos a medida que avanzan? (Duda 8) | Cuando se implementen retos de cuadrícula fuera del MVP, se contará cada instrucción una vez, incluido «repetir», comparando intentos del mismo reto. |
