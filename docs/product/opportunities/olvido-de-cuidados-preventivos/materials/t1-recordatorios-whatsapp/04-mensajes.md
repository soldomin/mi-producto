# T1 · Mensajes fijos: recordatorio, día 8 y baja

Prueba: T1 `recordatorios-whatsapp` (concierge) · [solution-tests.md](../../solution-tests.md)

Se mandan **tal cual**, solo cambian las variables entre `{{ }}`. Nadie agrega texto a mano: ni saludos personalizados, ni emojis, ni recordatorios extra. Son también los textos que T3 manda a aprobación de Meta.

## Recordatorio (3 días antes del vencimiento)

> Hola {{nombre_dueño}}. El {{fecha_vencimiento}} le toca a {{nombre_mascota}} {{cuidado}}.
>
> {{para_que_sirve}}
>
> Respondé con el número:
> 1. Ya lo hice
> 2. Saqué turno o lo compré
> 3. Lo paso para el… (decinos la fecha)
> 4. Otra cosa

- `{{cuidado}}`: "la vacuna antirrábica", "las vacunas", "el antiparasitario (pipeta)", etc.
- `{{para_que_sirve}}`: la línea de la tabla de frecuencias, tal como la dejó el veterinario.

**Respuestas de quien opera durante los 7 días** (son las únicas permitidas, para no empujar ni premiar la acción):

| Si responde | Se contesta |
|---|---|
| 1 o 2 | "Anotado." *(Si está en la submuestra de verificación:)* "Anotado. Si podés, mandanos la foto que comentamos (caja, libreta o turno)." |
| 3 con fecha | "Anotado, {{fecha}}." |
| 3 sin fecha | "¿Para qué fecha más o menos?" (una sola vez) |
| 4 u otro texto | "Gracias por contarnos." Si hace una pregunta, se responde lo justo, sin recomendar productos, lugares ni turnos. Si es una consulta de salud: "Para eso lo mejor es consultarlo con tu veterinario." **No se le pregunta por qué no actuó**: la causa se codifica solo con lo que haya dicho (M7). |
| BAJA | "Listo, te damos de baja. Borramos tus datos dentro de los 30 días." |

No se manda un segundo aviso dentro de los 7 días.

## Día 8 (solo a quienes no respondieron nada en los 7 días)

> Hola {{nombre_dueño}}. ¿Pudiste darle {{cuidado}} a {{nombre_mascota}}? Si no, ¿qué pasó?

*La respuesta va en la planilla de recordatorios, en las columnas del día 8. **No cuenta para la señal.***

Si no contesta el día 8, no se le vuelve a preguntar por ese recordatorio.

## Baja (al terminar la ventana de 6 semanas)

> Hola {{nombre_dueño}}. La prueba de avisos terminó: no te van a llegar más mensajes de este número.
>
> [Acá entra la oferta de T2a. Es material de T2 y no se arma acá. Si T2 no está lista, este bloque no va.]
>
> Vamos a borrar tus datos de contacto dentro de los 30 días. Si querés, podemos tener una charla de 15 minutos sobre cómo te resultó. Es opcional: respondé CHARLA si te interesa.

*Anotá la fecha de la baja y la fecha límite de borrado (+30 días).*
