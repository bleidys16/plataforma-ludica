# Plan técnico

## Arquitectura

Mantener las capas existentes: `app/rutas/` valida la petición y delega; `app/servicios/`
implementa las reglas de negocio (gestión de actividades, estrellas, progreso y métricas);
`app/modelos/` contiene las entidades SQLModel; `app/db.py` administra el motor y las
sesiones. No se debe incorporar lógica de negocio en los endpoints.

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : agrupa
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe

    CLASE {
        int id PK
        string nombre
        string codigo
    }
    NINO {
        int id PK
        string alias
        string avatar
        int clase_id FK
    }
    ACTIVIDAD {
        int id PK
        string titulo
        string descripcion
        int orden
    }
    PREGUNTA {
        int id PK
        string enunciado
        json opciones
        string respuesta_correcta
        int actividad_id FK
    }
    INTENTO {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```

`Intento` conserva cada ejecución completa; no se sobrescribe al repetir. El progreso por
actividad se obtiene tomando el máximo de estrellas calculado a partir de `aciertos` y
`total` (100 % = 3 estrellas, 70 % a 99 % = 2 estrellas, menos de 70 % = 1 estrella), y el
total del niño suma las mejores estrellas de cada actividad.

## Servicios propuestos

- `listar_actividades(sesion)`, `crear_actividad(sesion, datos)`, `obtener_actividad(sesion, id)`,
  `actualizar_actividad(sesion, id, datos)`, `eliminar_actividad(sesion, id)`: gestión CRUD de
  actividades con sus preguntas.
- `calcular_estrellas(aciertos, total)`: devuelve de 1 a 3 conforme a la regla de la mecánica Estrellas.
- `registrar_intento(nino_id, actividad_id, aciertos, total, duracion_segundos)`: valida,
  persiste el intento y calcula estrellas.
- `obtener_progreso(nino_id)`: devuelve mejor resultado por actividad y total acumulado.
- `obtener_metricas_docente(clase_id)`: devuelve estrellas por niño y actividad, actividades
  completadas sin repetir y tiempo total de juego.

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /salud | Estado del servicio | 200 |
| GET | /api/actividades | Listar actividades ordenadas por orden | 200 |
| POST | /api/actividades | Crear actividad con al menos 5 preguntas | 201 |
| GET | /api/actividades/{id} | Consultar una actividad con sus preguntas | 200 / 404 |
| PUT | /api/actividades/{id} | Reemplazar actividad y sus preguntas | 200 / 404 |
| DELETE | /api/actividades/{id} | Eliminar actividad y sus preguntas | 204 / 404 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`. Las reglas de la mecánica
Estrellas quedaron fijadas en `specs/respuestas-cliente.md`.
