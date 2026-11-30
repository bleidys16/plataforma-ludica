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
