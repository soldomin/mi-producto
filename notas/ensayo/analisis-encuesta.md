# Ensayo: análisis de la encuesta de olvido de cuidados preventivos

> **Datos sintéticos.** Este análisis es una práctica sobre `respuestas_encuesta.csv`, un set de 40 respuestas inventadas. No es evidencia: no se registra en `docs/product/`, no actualiza ninguna creencia de `overview.md` y no sirve para tomar las decisiones que figuran abajo. Las "decisiones" están escritas como si los datos fueran reales, solo para practicar el formato.

- **Instrumento:** `docs/product/evidence/surveys/2026-12-09-1104-olvido-de-cuidados-preventivos.md`
- **Campo (simulado):** del 14 al 22 de diciembre de 2026
- **Análisis:** 2026-12-10, con la skill `survey-design` (sección de análisis)

## 1. Denominador y muestra

| | n |
|---|---|
| Respuestas recibidas | 40 |
| Descalificadas | 4 (R009 y R025: S1 = No; R015: S2 = se ocupa otra persona; R033: vive fuera de Argentina, después de responder todo) |
| Parciales | 1 (R028: cortó después de Q4) |
| Válidas | 36 |
| — Mascotas propias (S3 = "Son míos") | **33** (32 completas + la parcial) |
| — "Las dos cosas" | 2 (R010, R036) |
| — Solo en tránsito | 1 (R020) |

**Canales:** Instagram 16, WhatsApp 24 (familia 11, amigos 8, facultad 5). Como no se sabe el alcance de ningún canal, no hay tasa de respuesta. Las fuentes son todas propias, así que todo lo que sigue es **direccional**: las 33 de mascotas propias superan apenas el n objetivo de 30 en total, y ningún corte llega a 30.

**Decisión de denominador que el diseño no resuelve.** La encuesta dice "mascotas propias (S3)", pero no aclara qué pasa con "Las dos cosas". Abajo uso **solo "Son míos"** como número principal y, cuando cambia algo, muestro también la cifra con "Las dos cosas" incluidas. Conviene escribir la regla en el diseño antes del campo real.

**Calidad de los datos (antes de leer resultados):**
- **R016** respondió "No sé" en todas las filas de Q2, "No sé cuándo le toca" en todas las de Q3 y "No me acuerdo" en Q4 y Q5, y tardó 97 s. Parece satisficing. Lo dejo en el cálculo, pero suma 1 caso a A y 1 a C.
- **R039** dice en Q4 que la veterinaria le avisó la última vacuna y en Q6a que hoy no le llega ningún aviso. Puede ser cierto (cambió de veterinaria), pero también puede ser una contradicción.
- **R012** marcó "Lo comparto", pero en Q8 escribió que de eso se encarga el marido. Está en el límite del screening (S2).
- **R032** marcó "siempre en fecha" en Q2, pero en Q8 contó que posterga la pipeta cuando no le alcanza la plata. Probablemente subdeclara el atraso.
- **R033** (descalificada) contestó todo antes de D1. Como el filtro de país va al final, se pierde tiempo del respondente y el dato se descarta igual. Lo anoto para el diseño (ver §6).

## 2. Por meta de aprendizaje

### A. Frecuencia del atraso: **confirma**

**Creencia:** al menos 1 de cada 3 tuvo un atraso de más de un mes o no sabe cuándo le toca la próxima. Confirma con 33% o más.

**Resultado:** **18 de 32 (56%)**. El denominador excluye a R013, que marcó "no aplica" en las dos filas. Con "Las dos cosas" incluidas da 20 de 34 (59%). Confirma con margen, incluso descartando a R016 (17/31, 55%).

**Qué lo explica:** casi todo viene del **antiparasitario**, no de la vacuna.

| Componente (n = 32) | Vacuna | Antiparasitario |
|---|---|---|
| Atraso de más de un mes en 12 meses (Q2 = Sí) | 6 (19%) | 13 (41%) |
| No sabe cuándo le toca (Q3) | 4 (13%) | 13 (41%) |

Si la creencia se midiera solo con la vacuna, quedaría cerca del umbral. Este resultado no confirma "los dueños se olvidan de los cuidados preventivos" en general: confirma que **pierden el rastro del antiparasitario**.

**Cortes previstos** (menos de 10 respuestas = sin muestra):

| Corte | Con atraso o sin saber | Lectura |
|---|---|---|
| 1 mascota | 6 / 20 (30%) | Por debajo del umbral |
| 2 o más mascotas | **12 / 12 (100%)** | Direccional (n = 12). Es la diferencia más grande de la encuesta, pero con una base estrecha |
| AMBA | 12 / 22 (55%) | |
| Interior | 6 / 10 (60%) | Sin diferencia con AMBA (n justo) |
| Menos de 35 | 9 / 15 (60%) | |
| 35 a 54 | 4 / 8 | Sin muestra |
| 55 o más | 5 / 9 | Sin muestra |

**Cómo leer el corte por cantidad de mascotas:** con una sola mascota, el problema casi no llega al umbral. Con dos o más, aparece en todos (12 de 12, **direccional**: un 100% sobre 12 casos puede bajar mucho con pocas respuestas más). Esto apunta a un sub-segmento ("varios calendarios que se cruzan", el perfil de Héctor) donde la oportunidad es mucho más intensa. Como son 12 casos de canales propios, no alcanza para afirmarlo: hay que verificarlo en entrevistas.

**Decisión (si fuera real):** la oportunidad sigue. Habría que considerar acotar el segmento a dueños de dos o más mascotas (corte direccional, n = 12: solo si las entrevistas lo sostienen) y nombrar el problema como "antiparasitario" más que como "vacunas".

### B. Aviso que ya tienen: **refuta según el umbral** (para la vacuna); se anotaría como **debilitada**

**Creencia:** menos de la mitad ya tiene un sistema que le avisa. Se refuta con 50% o más.

**Resultado (Q4, última vacuna):** **21 de 33 (64%)** se enteró por la veterinaria (18) o por una alarma o calendario propio (3). La creencia queda refutada. Q6a apunta en la misma dirección: hoy a 19 de 32 (59%) les llega algún aviso, y en Q6b la veterinaria aparece en 16 de esos 19.

**El control con el antiparasitario cuenta otra historia.** En Q5, solo **9 de 33 (27%)** se enteró del último antiparasitario por la veterinaria (6) o por una alarma (3). La respuesta más común es "Me acordé sin ningún aviso" (7), seguida de "apareció con pulgas o garrapatas" (4).

**El aviso de la veterinaria no cubre el antiparasitario.** De los 18 a quienes la veterinaria les avisó la vacuna, **8 tuvieron atraso del antiparasitario o no saben cuándo les toca**. En Q8 lo dicen con todas las letras:
> "la vete me manda whatsapp para la vacuna pero para la pastilla de las pulgas no" (R008)
> "la vacuna si me avisan pero el antipulgas lo doy cuando veo que se rasca" (R022)

**Cruce: aviso de la veterinaria × atraso del antiparasitario** (agregado por la devolución docente del 2026-12-10). ¿La disciplina de la vacuna "se derrama" hacia el antiparasitario? Base: mascotas propias, sin "no aplica" en el antiparasitario (n = 29). Atraso = Q2 antiparasitario "Sí" o Q3 antiparasitario "No sé cuándo le toca".

| Grupo (Q4 y Q5) | Atraso o sin saber, antiparasitario |
|---|---|
| La veterinaria no le avisó la vacuna | 9 / 12 (75%) |
| La veterinaria le avisó la vacuna, pero no el antiparasitario | 8 / 11 (73%) |
| La veterinaria le avisó la vacuna **y** el antiparasitario | **0 / 6** |

**Lectura (direccional: grupos de 6 a 12 casos, canales propios):** no se ve derrame. Que la veterinaria avise la vacuna no cambia el atraso del antiparasitario (73% contra 75%). Lo que va junto con no atrasarse es que avise **el antiparasitario mismo**. Eso apoya el mecanismo de un aviso específico por cuidado (A1, o A2 si la clínica avisa los dos). Una explicación alternativa queda abierta: las veterinarias que avisan el antiparasitario pueden ser las que lo venden, y sus clientes, los más ordenados. Llevarlo a la guía de clínicas ("¿quién vende el antiparasitario?").

**Por canal:** en WhatsApp, 15 de 21 tienen aviso para la vacuna; en Instagram, 6 de 12. El público más joven y de AMBA (Instagram) depende menos de la veterinaria. Es una diferencia de muestra antes que de segmento, y el n de Instagram es chico.

**Decisión (si fuera real):** para la vacuna, la app compite contra un aviso que ya funciona (la veterinaria por WhatsApp). Para el antiparasitario, compite casi contra la nada. Esto refuerza lo que mostró la meta A.

**Cómo se anotaría (si fuera real).** El 64% supera el umbral, pero sale de una muestra autoseleccionada por canales propios y con n justo (33). La anotación prudente no es "refutada" sino **debilitada**, y separando la creencia en dos:
- **Vacuna, debilitada:** "— Debilitada (encuesta, canales propios, n = 33, direccional): 21/33 (64%) tuvo aviso para la última vacuna. Pasa a refutada si se repite con n ≥ 30 por segmento o con una fuente menos sesgada (por ejemplo, los totales anónimos de una clínica)."
- **Antiparasitario, se sostiene:** "— Sin refutar (misma encuesta): 9/33 (27%) tuvo aviso para el último antiparasitario."

### C. Historial no disponible: **inconcluso**

**Creencia:** al menos 1 de cada 4 necesitó el historial fuera de su veterinaria y no lo tenía. Confirma con 25% o más, y la creencia exige un costo concreto.

**Resultado:** **8 de 33 (24%)**, justo debajo del umbral. Con "Las dos cosas" daría 9 de 35 (26%), justo arriba. El resultado depende de una regla de denominador que no está escrita, así que no se puede leer como confirmación ni como refutación.

**Costo concreto** (la respuesta abierta de Q7):
- **Con costo concreto: 1.** R019 volvió a pagar la antirrábica porque la otra veterinaria no entendía la libreta.
- **Con un episodio pero sin un costo claro: 3.** R003 (guardia sin saber las vacunas), R024 (la guardería pedía la libreta y la tenía la hermana) y R035 (la letra del veterinario anterior no se entendía).
- **Sin costo:** R037 ("la mande por foto a la noche, nada grave").
- **En blanco: 3,** entre ellos R016 (satisficing).

**Decisión (si fuera real):** no alcanza para cerrar `historial-no-disponible`, ni para un sí ni para un no. Se lleva a entrevistas el episodio de R019 (costo en plata) y el de R003 (guardia).

## 3. Abiertas: Q8 "lo más difícil" (codificada)

Respondieron 23 de 35 completas (12 en blanco, 34%). Uso las 35 completas, con tránsito incluido, porque esta pregunta no calcula ninguna creencia. Una respuesta puede caer en más de un tema.

| Tema | Menciones | Quiénes | Cita |
|---|---|---|---|
| Varios animales, varios calendarios | 5 | R003, R010, R024, R035, R036 | "cada uno tiene su calendario, me mareo" (R003) |
| La plata | 4 | R004, R020, R024, R032 | "la pipeta se va a un monton por mes y la voy estirando" (R004) |
| El aviso cubre la vacuna, no el antiparasitario | 4 | R001, R008, R022, R038 | "puse alarma para la vacuna pero para la pastilla nunca me organice" (R038) |
| No conoce el calendario o no ve la necesidad (gatos de interior) | 4 | R006, R013, R029, R031 | "no se si las gatas necesitan pipeta si no salen" (R006) |
| Coordinación entre personas | 3 | R010, R012, R019 | "ninguno sabe quien le dio la ultima" (R019) |
| Ninguna dificultad, ya lo tiene resuelto | 5 | R007, R017, R021, R026, R039 | "tengo todo agendado en Google Calendar" (R007) |

**Lectura:** de los 4 temas de dificultad que no son "ya resuelto", **solo uno es olvido puro** (el aviso que no cubre el antiparasitario). Los otros son **costo**, **no conocer el calendario** y **coordinación**, y un recordatorio no resuelve ninguno de los tres. Coincide con el hallazgo secundario del Reino Unido (costo y no saber para qué sirve). La causa del atraso es justo la meta que se pasó a entrevistas.

**Gatos de interior.** Los 4 "No le toca / no aplica" del antiparasitario (Q2) son de dueños de gatos (R002, R013, R023, R031), y R006 duda si hace falta. Que "no aplica" sea una creencia del dueño o una indicación del veterinario no se puede saber con una encuesta. Este grupo sale del denominador de A y puede estar escondiendo atrasos.

## 4. Insights

1. **El problema es el antiparasitario, no la vacuna.** Atraso del 41% contra 19%, y "no sé cuándo toca" del 41% contra 13%. *Acción:* replantear el foco del valor ("lo que vence cada mes o cada tres meses") y priorizar en las entrevistas episodios de antiparasitario.
2. **La veterinaria ya resuelve la vacuna y deja afuera el antiparasitario.** El 64% tiene aviso para la vacuna y el 27% para el antiparasitario. *Acción:* para `/explore-solutions`, el competidor a superar es el WhatsApp de la veterinaria. Una alternativa que complemente ese aviso (por ejemplo, para la veterinaria) es más plausible que una que lo reemplace.
3. **Con dos o más mascotas, todos tienen atraso** (12 de 12, contra 6 de 20 con una sola; **direccional**, n = 12 y canales propios). *Acción:* candidato a sub-segmento. Verificarlo en entrevistas antes de reescribir el brief.
4. **Una parte del atraso no se explica por olvido** (costo, calendario desconocido, coordinación). *Acción:* la meta 3 de la guía de entrevistas (causa del atraso) pasa a ser la más importante.

## 5. Preguntas "por qué" para entrevistas

- ¿Por qué la veterinaria avisa la vacuna y no el antiparasitario? ¿Lo vende ella o se compra en el pet shop? Llevarlo también a la guía de clínicas.
- Quienes tienen gatos y marcan "no aplica", ¿lo decidió el veterinario o es una suposición?
- Cuando el motivo es la plata (R004, R024, R032), ¿un aviso cambia algo o solo recuerda una compra que se posterga igual?
- Con varias mascotas, ¿el problema es acordarse o llevar la cuenta de cuál recibió qué?

## 6. Limitaciones y ajustes al diseño

- **Q5 reutiliza la opción "Nunca la vacuné / no aplica"** para el antiparasitario. La palabra "vacuné" no corresponde ahí. Cambiarla a "Nunca le di / no aplica".
- **D1 filtra el país al final** (R033 completó todo y quedó descalificada). Pasar el filtro de país al screening.
- **Falta una regla para "Las dos cosas"** en el denominador, y esa regla define C.
- Los cortes por edad no tienen muestra (8 y 9). Con canales propios, el corte por edad casi no se puede leer.
- Todo es autoselección por canales propios: los resultados son direccionales.

## 7. Pool de reclutamiento (opt-in)

Se aplica el criterio del diseño: R1 = No, R2 = No, R3 = Sí con consentimiento, S2 y S3 válidos, y Q2 con alguna fila distinta de "no aplica". Los contactos están en el CSV (son ficticios) y acá se listan solo los IDs.

| Prioridad | ID | Por qué |
|---|---|---|
| 1 | **R017** | **Contradice A.** Usa una app genérica, nunca se atrasa y le costó la carga inicial. Es el "resuelto" que la agenda pide entrevistar primero |
| 2 | R008, R022, R035, R001, R024 | Tienen aviso de la veterinaria para la vacuna (van contra la creencia B) y aun así se atrasan con el antiparasitario |
| 3 | R003, R019, R029 | Con atraso. R019 trae el único costo concreto del historial; R029 es primer perro y no conocía el calendario |
| 3 | R004 | Con atraso y causa de costo: sirve para la pregunta "¿un aviso cambia algo?" |
| aparte | R010 | "Las dos cosas", 6 o más animales, coordinación entre voluntarias (perfil Lucía). Se analiza aparte |

**Quedan fuera:** R007 y R038 (estudian o trabajan en UX/producto, R2 = Sí) y R030 (trabaja en el rubro, R1 = Sí: va a la guía de clínicas). Falta un "resuelto" mayor de 55 que dependa de la veterinaria (perfil Martín): R005, R018 y R021 encajan, pero no dieron opt-in.
