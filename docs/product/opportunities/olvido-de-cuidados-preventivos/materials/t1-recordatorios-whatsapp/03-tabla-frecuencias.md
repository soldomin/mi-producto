# T1 · Tabla de frecuencias (BORRADOR, revisión veterinaria pendiente)

Prueba: T1 `recordatorios-whatsapp` (concierge) · [solution-tests.md](../../solution-tests.md)

> **Estado: borrador armado por el equipo. No se usa para calcular ningún vencimiento hasta que la revise y la firme un veterinario matriculado.** Los intervalos de abajo son los habituales y sirven como punto de partida para esa revisión, no como indicación clínica. El veterinario puede corregir cualquier valor y la línea "para qué sirve" de cada cuidado.

## Regla de prioridad (la aplica quien opera)

1. Si la libreta tiene escrita la **fecha de la próxima dosis** que puso el veterinario de la mascota, se usa esa.
2. Si no, se calcula con la tabla, desde la fecha de la última dosis.
3. Si la última fecha es `no sabe` y la libreta no tiene la próxima fecha: **no se manda recordatorio** para ese cuidado. No se inventa una fecha, porque la plantilla la muestra. Se anota en `cuidados_sin_recordatorio` de la planilla de participantes como `{mascota}:{cuidado}=sin_fecha_base` (M1, ensayo 2026-12-14).
4. Si el veterinario de la mascota indicó no dar ese cuidado (por ejemplo, antiparasitario en un gato que no sale): **no se manda recordatorio**. Se anota como `{mascota}:{cuidado}=no_aplica_vet` (M4).
5. **Cachorros y gatitos de menos de 6 meses:** no se calcula con la tabla. Solo entran si la libreta tiene la próxima fecha escrita (regla 1).
6. Si el producto antiparasitario no está en la tabla o es `no sabe`, se usa el intervalo más corto de su tipo (externo o interno).

## Vacunas (adultos, más de 1 año)

| Especie | Vacuna | Intervalo habitual | Para qué sirve (línea del mensaje) | Revisado por vet |
|---|---|---|---|---|
| Perro | Antirrábica | 12 meses | "Protege contra la rabia, que es mortal y se contagia a las personas. En Argentina es obligatoria." | ☐ |
| Perro | Polivalente (séxtuple / óctuple) | 12 meses | "Protege contra moquillo, parvovirus y otras enfermedades graves y contagiosas." | ☐ |
| Gato | Antirrábica | 12 meses | "Protege contra la rabia, que es mortal y se contagia a las personas. En Argentina es obligatoria." | ☐ |
| Gato | Triple felina | 12 meses | "Protege contra enfermedades respiratorias y digestivas graves entre gatos." | ☐ |

*Si las dos vacunas vencen dentro de los mismos 30 días, se manda un único recordatorio de "vacunas".*

## Antiparasitarios

| Tipo | Presentación | Intervalo habitual | Para qué sirve (línea del mensaje) | Revisado por vet |
|---|---|---|---|---|
| Externo | Pipeta | 1 mes | "Evita pulgas y garrapatas, que además transmiten enfermedades." | ☐ |
| Externo | Comprimido mensual | 1 mes | ídem | ☐ |
| Externo | Comprimido trimestral | 3 meses | ídem | ☐ |
| Externo | Collar | según marca: de 4 a 8 meses (lo indica el vet) | ídem | ☐ |
| Interno | Comprimido o pasta (adultos) | 3 meses | "Evita parásitos intestinales, algunos de los cuales se contagian a las personas." | ☐ |

*Si el dueño usa un producto que cubre externos e internos, se manda un único recordatorio.*

## Firma de la revisión

- Veterinario/a: ______________________ · Matrícula: __________
- Fecha de la revisión: ____ / ____ / ______
- Cambios que pidió: ____________________________________________

Sin esta firma no se calcula ningún vencimiento.
