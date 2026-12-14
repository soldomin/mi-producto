# T1 · Ensayo de la mecánica (2026-12-14)

> **Procedencia: `synthetic`. Esto es un ensayo, no la prueba.** No participó ninguna persona real. Claude hizo de operador y también hizo de tres personas sintéticas del proyecto (Camila Ferreyra, Héctor Giménez y Martín Rossi), respondiendo como ellas. Lo que "hicieron" las personas lo inventó el ensayo: **no se suma a T1, no mueve ninguna creencia de `overview.md` y no entra en `/analyze-solution-tests`.** Solo sirve para ajustar el material, como prevé el diseño de T1 ("ensayo opcional").

## Por qué no se hizo con una persona real

- **No hay pool de opt-in.** La encuesta está en `ready-for-pilot` y todavía no salió al campo. Las 40 respuestas de `notas/ensayo/respuestas_encuesta.csv` son inventadas y no tienen contactos reales.
- **No hay canal.** Claude no tiene un número de WhatsApp para la prueba ni puede escribirle a nadie. El alta y los recordatorios los tiene que mandar una persona del equipo desde el número dedicado.
- **No se cumplen las condiciones previas del diseño.** La tabla de frecuencias no está firmada por un veterinario, y T1 no arranca antes del 2027-01-04.

## Cómo se corrió

- **Material:** el de esta carpeta, tal cual. Los mensajes se mandaron como dicen `02-guion-alta.md` y `04-mensajes.md`.
- **Tabla de frecuencias:** el borrador **sin firmar**. Ningún vencimiento calculado acá sirve para nada real.
- **Tiempo comprimido:** se simuló una ventana del 2027-01-04 al 2027-02-15. Los 7 días de cada recordatorio y el día 8 se recorrieron en el momento.
- **Supuesto del tiempo comprimido:** el alta se hizo el 12-14, tres semanas antes de la ventana. Por eso, en los antiparasitarios mensuales se supuso que la dosis de diciembre se aplicó en fecha y se programó la de enero. En la prueba real no hace falta suponerlo, porque el alta se hace la semana anterior a la ventana y la última fecha que se pregunta ya es la de diciembre.
- **Las personas:** se eligieron para forzar caminos distintos del material. Camila: novata, sin aviso, con la libreta ilegible. Héctor: alfabetización digital baja, dos animales, responde por audio. Martín: persona negativa, ya le avisa la veterinaria y tiene una alarma propia.
- **Aviso sobre Camila:** es diseñadora UX. **En la prueba real quedaría excluida** por el criterio R2 del reclutamiento. Acá entra solo como persona que hace el rol.

## Lo que pasó, por participante

### P01 · Camila Ferreyra (rol)

**Alta, 7 minutos.** Aceptó el consentimiento enseguida. Tiene un perro, Toto, de "más o menos un año, es adoptado".

- **Última vacuna:** "La libreta del refugio tiene stickers y cosas escritas a mano, no entiendo nada. ¿Te mando foto?". El guion no dice qué hacer con una foto de la libreta. Para no interpretarla, el operador anotó `no sabe`.
- **Último antiparasitario:** "La pipeta se la puse hace como 3 semanas, después del lío de las pulgas. El 20 de noviembre, más o menos".
- **Próxima fecha en la libreta:** "Debe estar, pero no la entiendo".
- **Aviso actual:** nadie. **Fecha a la vista:** no.
- **Causa declarada:** "No es que me olvidé: directamente no sabía que la pipeta era todos los meses". No entra en ningún código de la lista y quedó como `otra`.
- **Submuestra de verificación:** aceptó (1.ª).

**Recordatorios:**

1. **Pipeta.** Vencía el 2026-12-20 y caía antes de la ventana. Con una pipeta mensual, la siguiente vence el 2027-01-19 y el recordatorio sale el 01-16. Respondió "2" al día siguiente y mandó la captura de la compra en Mercado Libre. Queda como `turno_o_compra` y **verificada**.
2. **Vacunas.** Con fecha `no sabe`, el material dice tratarlas como vencidas y mandar el recordatorio en la primera semana. **Pero la plantilla obliga a poner una fecha** ("El {{fecha_vencimiento}} le toca…"), así que el operador tuvo que inventar una (2027-01-08). Eso choca con el diseño: "no se inventa". Camila respondió "4. No sé si ya la tiene, ¿me decís vos?". El operador contestó con el texto fijo ("Para eso lo mejor es consultarlo con tu veterinario") y ella dijo "ok" y no hizo nada más. Queda como `otra`, no cuenta como acción. Como respondió dentro de los 7 días, no recibe mensaje del día 8, y **la planilla no tiene dónde registrar por qué no actuó**.

### P02 · Héctor Giménez (rol)

**Alta, 18 minutos.** Lo primero que preguntó: "¿Esto es seguro? ¿No me van a pedir la tarjeta?". El operador le volvió a leer el consentimiento y aceptó.

**Respondió casi todo por audio.** El guion no prevé audios. El operador los transcribió en la planilla, y la transcripción entra en los minutos de alta.

Tiene dos animales:

- **Mora, gata de 12 años:**
  - Última vacuna: "En marzo, creo".
  - Antiparasitario: "No le doy, no sale nunca. El doctor me dijo que con ella no hace falta". La tabla no prevé el caso "no aplica por indicación del veterinario". El operador anotó `no_aplica` y no programó ningún recordatorio.
  - Además tiene insuficiencia renal, y no se sabe si el veterinario le cambió el plan de vacunas. Ese caso está cubierto por la regla 1: manda la fecha que figura en la libreta.
- **Rulo, perro de 10 años (nombre inventado por el ensayo):**
  - Antirrábica: "En la libreta dice próxima 15 de enero". Se usó la regla 1.
  - Pipeta: "Se la pongo el primero de cada mes, lo tengo en la agenda".

**Aviso actual:** la veterinaria, a veces, y solo de la vacuna. **Fecha a la vista:** "La tengo en la agenda". No queda claro si una agenda de papel cuenta como "a la vista": se anotó `no`, con una nota.

**Causa declarada:** "Compré la vacuna del perro dos veces, me confundí con los papeles de la gata". Quedó como `otra` (confusión entre los calendarios de los dos animales).

**Submuestra de verificación:** "¿Foto? No sé si me sale". No acepta.

**Recordatorios:**

1. **Antirrábica de Rulo.** Vence el 2027-01-15 y el recordatorio sale el 01-12. Respondió con un audio: "Sí, ya tengo turno con el doctor para el 15". Queda como `turno_o_compra`.
2. **Pipeta de Rulo.** Vence el 2027-02-01 y el recordatorio sale el 01-29. Respondió con un audio: "Ya se la puse, el primero como siempre". Queda como `hecho`. **La iba a poner igual** (agenda), y la acción declarada no distingue eso.

La pipeta del 2027-01-01 cae antes de la ventana y no se programó.

### P03 · Martín Rossi (rol)

**Alta, 4 minutos.** Primero preguntó "¿me van a mandar promociones?". Le respondieron que no, porque así lo dice el consentimiento.

- Tiene un labrador de 6 años.
- **Última vacuna:** "En agosto, me avisa la veterinaria". Vence en agosto de 2027, fuera de la ventana.
- **Antiparasitario:** comprimido trimestral, el último el 2026-11-05.
- **Aviso actual:** la veterinaria, solo de la vacuna, **y además** una alarma propia para el antiparasitario. La columna `recibe_aviso` admite un solo valor. Se anotó `veterinaria` y la alarma quedó en una nota.
- **Fecha a la vista:** no.
- **Causa declarada:** `nunca_se_paso`.
- **Submuestra de verificación:** aceptó (2.ª).

**Recordatorio:**

1. **Comprimido trimestral.** Vence el 2027-02-05 y el recordatorio sale el 02-02. No respondió en 7 días, así que queda como `sin_respuesta`. El día 8 contestó: "Sí, se lo di el 5, tengo alarma. Ya está resuelto, eh". Eso no cuenta para la señal y se anotó como causa `otra` ("ya tiene alarma propia", un caso que la lista no contempla).

## La mecánica de punta a punta

- **Las planillas** ([participantes](06-planilla-participantes-ensayo.csv), [recordatorios](07-planilla-recordatorios-ensayo.csv)) se completaron sin columnas huérfanas, con las excepciones que se listan abajo.
- **El cálculo de `05-guion-operador.md` corre** sobre 5 recordatorios de 3 dueños, con 3 que cuentan como acción. **Ese número no significa nada:** el ensayo es `synthetic`, queda por debajo del mínimo para leer (20 recordatorios de 10 dueños) y las respuestas las inventó el ensayo.
- **Lo que llevó más tiempo:** el alta de Héctor (18 minutos, por los audios). Es una observación sobre la carga de trabajo del operador. No es evidencia de usabilidad.

## Hallazgos para el material (se pueden arreglar con `/build-solution-test`)

| # | Qué pasó | Arreglo propuesto |
|---|---|---|
| M1 | La regla "si la fecha es `no sabe`, el cuidado se trata como vencido" obliga a inventar una fecha en la plantilla. Choca con el diseño ("no se inventa") y con el texto fijo, que es el mismo para todos. | No mandar recordatorio cuando la última fecha es `no sabe`. Esa mascota y ese cuidado quedan registrados como `sin_fecha_base` en la planilla de participantes, que ya es un dato: no sabe cuándo le toca. **Revierte la decisión 2 que aprobaste al guardar el material.** |
| M2 | Respuestas por audio. | Agregar al guion: el operador transcribe el audio en `respuesta_texto` y lo codifica igual que un texto. Los minutos de transcripción entran en los minutos de alta. |
| M3 | Fotos de la libreta. | Agregar al guion: el operador no interpreta la libreta. Si la fecha no es legible sin interpretarla, se anota `no sabe`. |
| M4 | Antiparasitario que el veterinario indicó no dar. | Agregar `no_aplica` (por indicación del veterinario) a la tabla y al alta. No se programa recordatorio. |
| M5 | `recibe_aviso` admite un solo valor, y Martín tiene aviso de la veterinaria y alarma propia. | Que la columna acepte varios valores separados por `+`, por ejemplo `veterinaria+alarma_propia`. |
| M6 | No queda claro si una agenda de papel cuenta como "fecha a la vista". | Definirlo en el guion: cuenta solo lo que se ve sin abrir nada (heladera, pared, tarjeta). Una agenda o la libreta no cuentan. |
| M7 | Si alguien responde dentro de la ventana y no actúa (Camila con la vacuna), no queda registrado por qué. | Codificar `causa_no_actuar` también con las respuestas `otra` y `pospone_sin_fecha` de la ventana, no solo con el día 8. Además, un código `ya_tiene_aviso_propio` para casos como el de Martín. |

**Aplicados el 2026-12-14** en `02-guion-alta.md`, `03-tabla-frecuencias.md`, `04-mensajes.md`, `05-guion-operador.md` y las dos planillas. La señal, el umbral, el mínimo para leer y la regla de decisión no cambiaron. Por M1, los cuidados `sin_fecha_base` ya no generan recordatorios: puede costar un poco más llegar al mínimo de 20.

## Hallazgos para el diseño (van a `/design-solution-tests`, no se tocan acá)

- **D1. Falta un código de causa.** "No conocía el calendario" (Camila) no entra en ningún código de causa declarada, y la guía de entrevistas lo sumó como causa propia después de su pretest. La lista de códigos es parte del diseño de T1, así que sumarlo es un cambio de diseño.
- **D2. Acción declarada no es lo mismo que acción causada por el aviso.** Héctor (agenda) y Martín (alarma) habrían actuado igual. El diseño lo cubre en parte con la lectura por `recibe_aviso`, pero esa lectura no incluye "tiene un sistema propio" (alarma o agenda). Hay que decidir si se suma como subsegmento direccional. No cambia el umbral.
