# T1 · Guion de quien opera el concierge

Prueba: T1 `recordatorios-whatsapp` (concierge) · [solution-tests.md](../../solution-tests.md)

Es para la persona del equipo que hace de "servicio". El participante solo ve mensajes de WhatsApp desde el número de la prueba. Todo lo demás pasa del lado del equipo.

## Antes de empezar

- [ ] Número de WhatsApp dedicado a la prueba, no personal (WhatsApp Business app alcanza: T1 no usa la API).
- [ ] Tabla de frecuencias **firmada por un veterinario** ([03-tabla-frecuencias.md](03-tabla-frecuencias.md)).
- [ ] Planillas creadas a partir de [06-planilla-participantes.csv](06-planilla-participantes.csv) y [07-planilla-recordatorios.csv](07-planilla-recordatorios.csv), en un lugar al que solo accede el equipo.
- [ ] Fechas fijas: reclutamiento y alta del [fecha] al [fecha]; ventana de vencimientos de **6 semanas**, del [inicio, no antes del 2027-01-04] al [inicio + 42 días].

## Pasos y tiempos

| Paso | Qué ve el participante | Qué hace el equipo | Tiempo máximo |
|---|---|---|---|
| 1. Reclutamiento | el mensaje de [01](01-mensaje-reclutamiento.md) | manda el mensaje y anota el origen | semana de alta |
| 2. Alta | las preguntas de [02](02-guion-alta.md) | carga las respuestas y anota los minutos de alta | responde en menos de 24 h; el alta queda cerrada antes de que empiece la ventana |
| 3. Calendario | nada | calcula con la tabla las próximas fechas (sin recordatorio para los cuidados `sin_fecha_base` o `no_aplica_vet`), y anota en la planilla de recordatorios solo las que **vencen dentro de la ventana** (una fila por recordatorio, con `fecha_envio_prevista` = vencimiento − 3 días) | antes del primer día de la ventana |
| 4. Recordatorio | el mensaje de [04](04-mensajes.md) | lo manda el día previsto, entre las 10 y las 12, y anota la fecha de envío real | ese día |
| 5. Ventana de 7 días | nada, salvo las respuestas de la tabla de [04](04-mensajes.md) | anota la respuesta textual, la fecha y el código | contesta en menos de 24 h |
| 6. Día 8 | el mensaje del día 8, solo si no respondió | anota la respuesta en las columnas del día 8 | día 8 desde el envío |
| 7. Baja | el mensaje de baja | lo manda al cerrar la ventana y agenda el borrado | último día de la ventana; borrado antes de 30 días |

**Si un mensaje sale tarde** (más de 1 día después de lo previsto), se manda igual y se marca `envio_tarde = sí`. **Si no sale**, no se recupera: la fila queda `no_enviado` y no cuenta en el cálculo.

## Cómo se codifica cada respuesta (dentro de los 7 días)

| Respuesta | `codigo_respuesta` | `cuenta_como_accion` |
|---|---|---|
| "1", "Ya lo hice" o un texto equivalente ("ya le puse la pipeta") | `hecho` | sí |
| "2", "Saqué turno o lo compré" o equivalente | `turno_o_compra` | sí |
| "3" **con fecha** | `pospone_con_fecha` | sí |
| "3" sin fecha, y no la da cuando se le pregunta | `pospone_sin_fecha` | no |
| "4" u otro texto que no sea una acción ("no tengo plata", "no sé") | `otra` | no |
| Sin respuesta en 7 días | `sin_respuesta` | no |

Un audio se transcribe con el prefijo `(audio)` y se codifica igual que un texto (M2). Lo que cuenta es lo que **declara**, no lo que se infiere. Si hay dudas, codifican dos personas del equipo por separado y se anota el acuerdo en `notas`.

## Causa de no actuar (`causa_no_actuar`)

Se completa en toda fila que **no** cuenta como acción (M7):
- con `otra` o `pospone_sin_fecha`: a partir de lo que dijo dentro de la ventana, sin preguntarle nada;
- con `sin_respuesta`: a partir de la respuesta del día 8.

| Código | Cuándo |
|---|---|
| `olvido` | se le pasó igual |
| `plata` | por el costo |
| `no_ve_necesidad` | no le parece necesario o urgente |
| `ya_aviso_vete` | ya le había avisado la veterinaria |
| `ya_tiene_aviso_propio` | ya tenía alarma, calendario o agenda propia y lo hizo (o lo va a hacer) por eso |
| `no_sabe_si_la_tiene` | no sabe si ya está aplicada |
| `otra` | cualquier otra cosa (anotá el texto) |
| `sin_dato` | no dijo por qué y no contestó el día 8 |

Las filas que cuentan como acción llevan `no_aplica`.

## Cálculo de la señal (al cerrar la ventana)

1. **Filas válidas:** recordatorios con `estado_envio = enviado`.
2. **Tope por dueño:** de cada dueño se toman como máximo **los primeros 3 recordatorios por fecha de envío**. Se elige así para que nadie pueda decidir después cuáles entran.
3. **Mínimo para leer:** 20 o más recordatorios de **10 o más dueños distintos**. Si no se llega, el resultado es `inconclusive`.
4. **Señal** = recordatorios con `cuenta_como_accion = sí` ÷ recordatorios válidos.
5. **Regla de decisión (fija en el diseño):** 50% o más → `continue`; entre 30% y 49% → `change`; menos de 30% → `discard`.

**Lecturas adicionales** (no cambian la decisión; se informan con su n y como **direccionales**):
- Por subsegmento: `mascotas` (1 vs. 2 o más) y `recibe_aviso` (nadie vs. veterinaria; y dentro de veterinaria, si avisa también el antiparasitario).
- Cruce `causa_alta` × acción.
- `causa_no_actuar` entre quienes no actuaron (de la ventana o del día 8).
- Submuestra de verificación: proporción de acciones declaradas con foto que las confirma (con menos de 70%, se pone una advertencia en el resultado) y tasa de acción de la submuestra comparada con la del resto.
- Piso de `tarjeta-proxima-dosis`: tasa de acción de quienes tienen `fecha_a_la_vista = sí` comparada con la del resto.
- Cuántos participantes tienen algún cuidado `sin_fecha_base` (no saben cuándo le toca). No entra en la señal: se informa aparte, con su n.
