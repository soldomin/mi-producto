---
created: 2026-12-10 12:30
opportunity: olvido-de-cuidados-preventivos
solutions: docs/product/opportunities/olvido-de-cuidados-preventivos/solutions.md
status: designed
---

# Pruebas de solución para: los dueños de mascotas pierden el rastro de los cuidados preventivos

## Por qué probar

Hay una sola alternativa en prueba: `recordatorios-whatsapp`. Lo que se sabe del problema es `secondary` y `synthetic`, y nadie reaccionó todavía a un recordatorio como este. Su creencia de valor sigue abierta: no se sabe si un aviso a tiempo hace que el dueño actúe o si el atraso viene de otra cosa (plata, no verle la necesidad) que ningún aviso resuelve. Esta prueba ataca esa creencia antes de construir cualquier cosa.

## T1. recordatorios-whatsapp: recordatorios a mano por WhatsApp

- **Estado de la prueba:** ready
- **Diseñada:** 2026-12-10
- **Creencia a prueba:** "[feature: recordatorios-whatsapp] [value] Al menos el 50% de los recordatorios de vencimiento enviados por WhatsApp termina en una acción declarada (aplicó, sacó turno, compró o pospuso con fecha) dentro de los 7 días." (`overview.md`)
- **Riesgo:** [value]
- **Tipo de prueba:** concierge
- **Qué hacemos:**
  1. **Alta.** Desde un número de WhatsApp dedicado a la prueba (no el personal), una persona del equipo escribe al participante, le explica la prueba, pide el consentimiento y le hace las preguntas de carga: especie, edad, fecha (o mes) de la última vacuna, y fecha y producto del último antiparasitario. Si no sabe una fecha, se registra "no sabe" y no se inventa. Al final del alta, y antes de cualquier recordatorio, una pregunta más: "La última vez que se te pasó una vacuna o un antiparasitario, ¿qué pasó?". La respuesta se codifica como **causa declarada** (olvido / plata / no le veía la necesidad / coordinación con otra persona / nunca se le pasó / otra).
  2. **Calendario.** Con una tabla de frecuencias validada por un veterinario real (ver Material), se calcula la próxima vacuna y el próximo antiparasitario de cada mascota. Solo entran en la prueba los vencimientos que caen dentro de la ventana.
  3. **Recordatorio.** 3 días antes de cada vencimiento se manda un único mensaje con la plantilla fija: qué toca, para qué sirve (una línea) y las opciones de respuesta "Ya lo hice", "Saqué turno o lo compré", "Lo paso para el…" y "Otra cosa". El texto es el mismo para todos, y no se agrega nada a mano.
  4. **Sin insistir.** En los 7 días siguientes no se manda un segundo aviso. Si el participante escribe, se responde, pero no se le empuja a actuar.
  5. **Cierre del recordatorio, día 8.** Solo a quienes no respondieron se les manda una sola pregunta: "¿Pudiste darle [X]? Si no, ¿qué pasó?". La respuesta se anota aparte: **no cuenta para la señal**, que es la acción declarada dentro de los 7 días. Sirve para separar "lo hizo y no avisó" de "no lo hizo", y para saber por qué no lo hizo (olvido igual, plata, no le ve la necesidad, ya le avisó la veterinaria).
  6. **Baja.** Al terminar la ventana se avisa que la prueba terminó, se borran los datos de contacto en los 30 días siguientes y se ofrece una charla de 15 minutos (opcional) sobre la experiencia.
- **Con quién:**
  - **Perfil:** dueños de perros o gatos propios en Argentina que se ocupan de las vacunas y los antiparasitarios y que tienen al menos un vencimiento dentro de la ventana.
  - **Cantidad:** de 12 a 15 dueños, para llegar a 20 recordatorios o más.
  - **Reclutamiento:** del pool de opt-in de la encuesta (R3 = sí con consentimiento, R1 = no, R2 = no), y entre quienes se entrevisten, al final de la entrevista.
  - **Mezcla buscada:** al menos 4 que hoy no reciben aviso de nadie y al menos 3 a quienes ya les avisa la veterinaria. Ese segundo grupo muestra si el aviso suma algo donde ya existe uno. Además, al menos 4 con dos o más mascotas, el grupo donde el ensayo sugirió más atraso.
  - **Excluidos:** compañeros del curso, personas que trabajan en el rubro o en producto o UX, las respuestas del piloto de la encuesta y animales en tránsito o de refugio, que se analizan aparte y no entran en esta prueba.
- **Material necesario:** guion de alta con consentimiento (Ley 25.326: para qué se usan los datos, quién los ve, cuándo se borran y cómo pedir la baja); tabla de frecuencias de vacunas y antiparasitarios por especie y edad, revisada por un veterinario real antes de empezar; plantilla única del recordatorio; mensaje del día 8; y planilla de registro (ver Señal). **Queda afuera a propósito:** app, automatización, historial, links a productos o pet shops, turnos, promociones y cualquier contenido extra. Todo eso es algo que la prueba no observaría.
- **Material:** [materials/t1-recordatorios-whatsapp/](materials/t1-recordatorios-whatsapp/) (2026-12-14). Antes de correr, un veterinario matriculado tiene que firmar la tabla de frecuencias (`03-tabla-frecuencias.md`).
- **Duración:** 1 semana de reclutamiento y alta, más **6 semanas** de ventana de vencimientos. El antiparasitario mensual o trimestral asegura que caigan vencimientos dentro de la ventana. Arranca después de las entrevistas (meta de la agenda: 2026-12-23) y no antes del 2027-01-04, para no medir durante las fiestas.
- **Señal y umbral:**
  - **Unidad:** el recordatorio enviado, no la persona.
  - **Señal:** proporción de recordatorios que terminan en una acción declarada (cualquiera de las tres primeras respuestas, o un mensaje equivalente escrito por el participante) dentro de los 7 días, sin un segundo aviso. "Lo paso para el…" cuenta solo si trae una fecha.
  - **Umbral:** **50% o más pasa**.
  - **Mínimo para leer:** 20 recordatorios de al menos 10 dueños distintos, con un máximo de 3 recordatorios por dueño en el cálculo. Por debajo de eso, el resultado es `inconclusive`.
  - **Lectura de control por dueño** (devolución docente, 2026-12-16). Como la unidad es el recordatorio, unos pocos dueños muy activos o muy pasivos pueden mover el total aunque cada uno aporte como máximo 3. Junto al total se informan, con el mismo tope: la **proporción de dueños con al menos una acción declarada** y el **promedio de la tasa de cada dueño** (cada dueño pesa lo mismo). No cambia la regla de decisión, que se calcula por recordatorio. Si el total y el promedio por dueño quedan de lados distintos del 50%, el resultado de T1 se informa con esa advertencia (igual que con la verificación) y el paso siguiente lee las dos.
  - **Se registra por recordatorio:** ID del participante, especie, tipo (vacuna o antiparasitario), fecha de envío, respuesta y fecha de respuesta, si contó como acción (sí o no), si la acción se verificó (sí, no o no aplica), la respuesta del día 8 y la causa de no actuar (olvido / plata / no ve la necesidad / ya le avisó la veterinaria / otra).
  - **Se registra por participante:** si hoy recibe aviso de alguien (sí o no), si tiene la próxima fecha anotada a la vista en la casa (tarjeta, imán o papel en la heladera; es el piso de `tarjeta-proxima-dosis`), la causa declarada en el alta, la cantidad de mascotas, si está en la submuestra de verificación y los minutos que llevó el alta. El tiempo del alta es una observación para la creencia de usabilidad, no la prueba de esa creencia.
  - **Cruce previsto: causa declarada × acción tras el recordatorio** (devolución docente, 2026-12-10). Separa olvido de costo o criterio: si quienes declararon "olvido" actúan mucho más que quienes declararon "plata" o "no le veía la necesidad", el aviso resuelve solo la parte de olvido y el segmento a apuntar es ese. Se lee junto con la causa del día 8, que es la de este episodio y no la de memoria. Con 12 a 15 dueños, cada grupo va a tener pocos casos: es **direccional** y no cambia la regla de decisión, que se calcula sobre el total.
  - **Lectura por subsegmentos** (devolución docente, 2026-12-10). Además del total, la señal se informa por separado para: **1 mascota vs. 2 o más** y **sin aviso de nadie vs. ya le avisa la veterinaria** (y, dentro de este, si la veterinaria avisa también el antiparasitario). La pregunta es si el mecanismo funciona distinto donde el atraso es mayor. Cada subsegmento va a tener entre 3 y 8 dueños: es **direccional**, se reporta con su n y no cambia la regla de decisión.
  - **Verificación de la acción en una submuestra** (devolución docente, 2026-12-10). Para calibrar cuánto se sobre-reporta la acción declarada:
    - **Quiénes:** en el alta se ofrece a todos, y entran los primeros 5 que aceptan (no se eligen después de ver cómo responden).
    - **Qué:** cuando respondan "Ya lo hice" o "Saqué turno o lo compré", se les pide una foto de la caja o el blíster del antiparasitario, del sello en la libreta o de la confirmación del turno. Sin personas ni datos de terceros en la foto; se borra junto con el resto de los datos.
    - **Qué se calcula:** la proporción de acciones declaradas que se pudieron verificar. No reemplaza la señal: si queda por debajo del 70%, el resultado de T1 se informa con esa advertencia y el paso siguiente (wizard-of-oz) pide verificación en toda la muestra.
    - **Sesgo:** pedir una prueba puede hacer que esa submuestra actúe más. Por eso sus recordatorios se informan también aparte, y se compara su tasa con la del resto.
- **Regla de decisión:**
  - **continue** si el 50% o más de los recordatorios termina en una acción declarada.
  - **change** si queda entre el 30% y el 49%. En ese caso se mira la causa de no actuar en el día 8. Si domina "plata", se reformula en combinación con `envio-antiparasitario` o con información de costo. Si domina "no ve la necesidad", se le suma el contenido de `plan-al-calendario`. Si domina "ya le avisó la veterinaria", se reorienta hacia quienes no tienen aviso. La versión cambiada lleva su propia prueba.
  - **discard** si queda por debajo del 30%: el atraso no viene del olvido y un aviso no lo resuelve. Se vuelve a `solutions.md` para revisar `recordatorios-veterinaria`, `plan-al-calendario` y `envio-antiparasitario`.
- **Procedencia esperada:** `real`, siempre que los participantes sean dueños del segmento reclutados como dice arriba.
  - **Ensayo opcional:** antes de la prueba se puede hacer un ensayo de la mecánica con 2 o 3 compañeros (alta, plantilla, planilla). Ese ensayo es `synthetic`, sirve solo para ajustar el material y no se suma a la prueba ni anota ninguna creencia.
- **Sesgo conocido:** saber que participan de una prueba puede hacer que respondan más que con un servicio real. Por eso no se insiste ni se agradece la acción mientras dura la ventana, y el paso siguiente lo corrige con más gente y más tiempo.
- **Paso siguiente si pasa:** wizard-of-oz con envío semiautomático y un alta que el dueño completa solo por chat, con 30 dueños o más durante 3 meses. Mide si la acción se sostiene en el segundo y el tercer recordatorio, que es el indicador temprano del outcome (90 días). Ese paso incluye la prueba de usabilidad del alta (`[usability]`) y antes de empezar requiere la consulta con tecnología sobre el costo de la API de WhatsApp Business (`[feasibility]`). **Tampoco arranca sin un resultado de T2:** si T1 pasa y ningún pagador aparece, se valida el uso pero no el modelo.

## T1p. recordatorios-whatsapp: piloto real de T1, chico y con fechas de libreta

Agregada el 2026-12-14. T1 está bloqueada por tres cosas: no hay pool de opt-in, falta la firma del veterinario y la ventana no arranca antes del 2027-01-04. Esta es la versión más chica de T1 que se puede correr con personas reales esquivando los dos primeros bloqueos. **No reemplaza a T1 y no decide nada sobre la alternativa.**

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-14
- **Creencia a prueba:** la misma que T1 ("[feature: recordatorios-whatsapp] [value] Al menos el 50% de los recordatorios… termina en una acción declarada… dentro de los 7 días."). **Este piloto no la puede pasar ni refutar** (ver Regla de decisión).
- **Riesgo:** [value]
- **Tipo de prueba:** concierge (el de T1, a menor escala)
- **Qué hacemos:** los pasos 1 a 6 de T1, con el mismo material ([materials/t1-recordatorios-whatsapp/](materials/t1-recordatorios-whatsapp/)) y dos diferencias:
  1. **Reclutamiento solo al final de las entrevistas** (versión B de `01-mensaje-reclutamiento.md`). No depende de la encuesta.
  2. **Solo entran los cuidados que tienen la próxima fecha escrita en la libreta por su veterinario** (regla 1 de `03-tabla-frecuencias.md`). No se calcula ningún vencimiento con la tabla, así que no hace falta la firma. Los cuidados sin fecha en la libreta se anotan en `cuidados_sin_recordatorio` como `{mascota}:{cuidado}=sin_fecha_libreta`, y quedan sin recordatorio.
  - La plantilla del recordatorio lleva la línea "para qué sirve". Hasta que el veterinario la revise, se usa una versión neutra que no es una indicación clínica: "Es la fecha que anotó tu veterinario en la libreta."
- **Con quién:**
  - **Perfil y excluidos:** los mismos de T1.
  - **Cantidad:** de 4 a 6 dueños, de entre los 10 a 12 entrevistados de la guía de dueños. Tienen que tener al menos un cuidado con la próxima fecha en la libreta que venza dentro de la ventana.
  - **Mezcla:** no se busca. Se registra la que salga (aviso actual, cantidad de mascotas, sistema propio).
- **Material necesario:** el de T1, sin la tabla firmada. Las planillas se copian en una carpeta aparte (`materials/t1-recordatorios-whatsapp/piloto-2027-01/`) para que estas filas no se mezclen con las de T1.
- **Material:** el de T1 (2026-12-14), con las dos diferencias de arriba. Lo único nuevo es la copia de las planillas, que se arma al empezar.
- **Duración:**
  - **Alta:** del 2026-12-28 al 2027-01-03.
  - **Recordatorios:** se envían del 2027-01-04 al 2027-01-17.
  - **Cierre:** con el día 8 del último recordatorio, a más tardar el 2027-01-25. Después viene la baja.
- **Señal y umbral:**
  - **Señal:** la de T1, calculada igual, con el tope de 3 recordatorios por dueño.
  - **Resultado fijado de antemano: `inconclusive`.** Con 4 a 6 dueños y 2 semanas no se llega al mínimo de T1 (20 recordatorios de 10 dueños). La proporción se informa con su n y **no se compara contra el 50%**.
  - **Lo que sí se mira** (descriptivo, con su n):
    - la lectura de control por dueño de T1 (proporción de dueños con al menos una acción y promedio de la tasa de cada dueño), para ensayar el cálculo con datos reales;
    - si los dueños reales contestan el aviso, sea con acción o no: proporción de recordatorios con cualquier respuesta dentro de los 7 días;
    - las causas de no actuar, de la ventana y del día 8;
    - los minutos de alta;
    - cada vez que quien opera tuvo que salirse del material: qué pasó y qué hizo.
- **Regla de decisión:**
  - **Sobre la alternativa:** ninguna. El resultado es `inconclusive` y no mueve la creencia en `overview.md`. Pase lo que pase, `recordatorios-whatsapp` sigue a la espera de T1.
  - **Sobre el material (lo único que decide este piloto):** si quien opera tuvo que salirse del material al menos una vez, el material se corrige con `/build-solution-test` antes de T1. Si nadie contestó ningún recordatorio, antes de T1 se revisa la plantilla y el horario de envío, sin cambiar la señal ni el umbral.
  - **Los recordatorios del piloto no se suman a T1**, porque la muestra es distinta (solo fechas de libreta) y la ventana es más corta. Quienes participen pueden seguir en T1, pero sus recordatorios de T1 se informan también aparte.
- **Procedencia esperada:** `real`. Son dueños reales del segmento, aunque el n no alcanza para leer la creencia.
- **Sesgo conocido:**
  - Quien tiene la próxima fecha escrita en la libreta probablemente se olvida menos que el resto, y la muestra queda sesgada a favor del aviso.
  - Además, los participantes vienen de una entrevista sobre el tema, que los acaba de hacer pensar en los cuidados.
  - Las dos cosas empujan la tasa hacia arriba: un número alto acá no anticipa que T1 vaya a pasar. Un número bajo, en cambio, sí es una alerta.
- **Paso siguiente:** T1, tal como está diseñada, con el material corregido.

## T2. recordatorios-whatsapp: quién paga (en paralelo a T1)

Agregada el 2026-12-10 por la devolución docente: la viabilidad de A1 depende del pagador, y conviene seguirla a la par de la prueba de comportamiento para no terminar con uso validado y sin modelo.

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-10
- **Creencias a prueba** (`overview.md`):
  - **T2a, dueño:** "[opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño (B2C): al menos 1 de cada 10 dueños que usan el producto de forma recurrente paga un plan mensual equivalente a USD 2 o más."
  - **T2b, clínica:** "[opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria (B2B): … al menos 1 de cada 5 clínicas contactadas acepta pagar un abono mensual equivalente a USD 20 o más …"
- **Riesgo:** [viability]
- **Tipo de prueba:** T2a, oferta de pago real al cierre del concierge. T2b, conversación de compra con una propuesta concreta.
- **Qué hacemos:**
  - **T2a, al cierre de T1.** En el mensaje de baja (paso 6 de T1), y no antes, para no contaminar la señal de T1: "Si querés seguir recibiendo los avisos, cuesta [ARS equivalente a USD 2] por mes. Te mandamos el link de pago del primer mes." Quien paga recibe el servicio a mano un mes más. Si el equipo decide no seguir, se le devuelve el pago y se le avisa.
  - **T2b, después de las conversaciones con clínicas (2026-12-23).** A las clínicas que mostraron pérdida de consultas y un decisor propio (metas 1 y 3 de la guía de clínicas), se les vuelve a escribir con una propuesta concreta: "Tus clientes reciben el aviso de vacuna y antiparasitario por WhatsApp, con el nombre de la clínica, por USD 20 por mes. Piloto pago de 1 mes." Es la combinación A1 + A2: la clínica paga y el aviso le llega al dueño por WhatsApp.
- **Con quién:** T2a, los mismos 12 a 15 participantes de T1. T2b, al menos 5 clínicas que hayan pasado por la conversación inicial.
- **Señal y umbral:**
  - **T2a:** dueños que pagan el primer mes, sobre los que terminaron T1. **Pasa con 2 o más** (el equivalente a 1 de cada 10 con este n). Con 12 a 15 personas, el resultado es **direccional**: 0 pagos es una señal en contra, no una refutación.
  - **T2b:** clínicas que aceptan el piloto pago (pagan o firman el compromiso con fecha de inicio), sobre las contactadas. **Pasa con 1 de cada 5 o más.** "Me interesa, avisame" no cuenta.
- **Regla de decisión:**
  - **T1 pasa y T2b pasa:** continue con A1 + A2 combinadas (la clínica paga).
  - **T1 pasa, T2a pasa y T2b no:** continue B2C, con el precio como creencia a reforzar en el wizard-of-oz.
  - **T1 pasa y ningún pagador aparece:** change. No se avanza al wizard-of-oz. Se vuelve a `solutions.md` a revisar otro pagador (el laboratorio, que ya financia recordatorios según el research, o `envio-antiparasitario`).
  - **T1 no pasa:** T2 se informa igual, pero no rescata la alternativa.
- **Procedencia esperada:** `real`.
- **Sesgo conocido:** en T2a, los participantes conocen al equipo y pueden pagar por cortesía. Por eso cuenta solo el pago, no la intención, y se registra si el participante viene de la red personal.

## T3. recordatorios-whatsapp: costo de la API de WhatsApp Business (en paralelo a T1)

Agregada el 2026-12-14. El wizard-of-oz necesita esta cifra antes de arrancar, y T2 necesita saber cuál es el precio mínimo que cubre el costo de envío. Se puede correr ya, porque no necesita usuarios.

- **Estado de la prueba:** designed
- **Diseñada:** 2026-12-14
- **Creencia a prueba:** "[feature: recordatorios-whatsapp] [feasibility] El costo de enviar los recordatorios por la API de WhatsApp Business, por mascota y por año, entra en el precio que pague quien termine pagando (dueño o clínica)." (`overview.md`)
- **Riesgo:** [feasibility]
- **Tipo de prueba:** technical test. **Responsable:** tecnología (la persona del equipo que se ocupa de la parte técnica).
- **Qué hacemos:**
  1. **Tarifa vigente.** Se baja la tabla oficial de precios de Meta para Argentina (plantillas de utilidad y de marketing) y la comisión del proveedor que se usaría (Cloud API directa o un BSP). Se anota la fecha de la consulta. Esa tabla queda fija para el cálculo.
  2. **Categoría real de las plantillas.** Con una cuenta de prueba de WhatsApp Business, se mandan a aprobación las dos plantillas de T1: el recordatorio y el mensaje del día 8. Se registra si las aprueban y con qué categoría (utilidad o marketing). Si alguna queda como marketing, se reescribe **una sola vez** sacando lo que suene a promoción y se vuelve a mandar.
  3. **Envío de control.** Se mandan las plantillas aprobadas a 2 o 3 números del equipo para confirmar que llegan, que las respuestas rápidas funcionan y que contestar dentro de las 24 h no genera otro cargo.
  4. **Cálculo por mascota y por año**, en dos escenarios fijados ahora:
     - **Peor caso:** vacuna anual + antiparasitario mensual = 13 recordatorios + 13 mensajes del día 8 = 26 plantillas por año.
     - **Caso típico:** vacuna anual + antiparasitario trimestral = 5 recordatorios + 5 mensajes del día 8 = 10 plantillas por año.
- **Con quién:** nadie del segmento. Solo números del equipo.
- **Material necesario:** cuenta de prueba de WhatsApp Business con un número verificable (la arma tecnología); los textos de las dos plantillas de T1 (salen del material de T1); y una planilla de cálculo con tarifa, fecha, categoría de cada plantilla, mensajes por año en cada escenario y costo por mascota y por año. **Queda afuera a propósito:** automatización de envíos, alta por chat, integración con un CRM y cualquier otra plantilla. Nada de eso cambia el costo unitario que se mide acá.
- **Material:** pendiente. Lo arma `/build-solution-test` en `materials/`.
- **Duración:** 1 semana, sobre todo por los tiempos de aprobación de Meta. Termina antes de la baja de T1, que es cuando sale la oferta de T2a.
- **Señal y umbral:**
  - **Señal 1:** la categoría asignada a cada plantilla. **Pasa** si las dos quedan como utilidad, como mucho después de una reescritura.
  - **Señal 2:** costo de mensajería por mascota y por año en el **peor caso**, con la tarifa de la categoría asignada. Regla: el costo de mensajería no puede superar el 10% del ingreso.
    - **B2C:** pasa si cuesta **USD 2,40 o menos** por mascota y por año (10% de USD 2 × 12 meses).
    - **B2B:** pasa si un abono de USD 20 por mes alcanza para **200 mascotas activas o más** por clínica dentro de ese 10% (USD 24 por año ÷ costo por mascota ≥ 200). El 200 es `assumption`, se fija ahora y no se corrige con lo que salga de las conversaciones con clínicas. Si esas conversaciones muestran otro tamaño, va como nota al lado del resultado.
- **Regla de decisión:**
  - **continue:** las dos plantillas quedan como utilidad y el peor caso pasa en los dos escenarios de pagador.
  - **change:**
    - Si el peor caso pasa en un solo escenario, T2 sigue y solo puede continuar el pagador donde la cuenta cierra.
    - Si solo pasa el caso típico, se recortan mensajes (sin día 8, o antiparasitario cada 3 meses) y la versión recortada se vuelve a probar en T1 o en el wizard-of-oz.
    - Si después de reescribirla alguna plantilla queda como marketing, se recalcula con esa tarifa y se aplica esta misma regla.
  - **discard** del canal WhatsApp si ni siquiera el caso típico pasa en algún escenario: el aviso funciona pero el canal no se paga. Se vuelve a `solutions.md` para revisar mecanismos sin costo por mensaje (`tarjeta-proxima-dosis`, `plan-al-calendario`) o un pagador que absorba el costo (el laboratorio).
- **Procedencia esperada:** `real` para la categoría y la aprobación de las plantillas, porque las decide Meta sobre los textos reales. `secondary` para la tarifa, que sale de la tabla oficial, con la fecha de consulta. El costo facturado de verdad recién se ve en el wizard-of-oz.
- **Sesgo conocido:** la tarifa puede cambiar (Meta ya cambió su modelo de precios). Por eso el resultado se anota con la fecha de la tabla y se recalcula antes del wizard-of-oz.
- **Paso siguiente si pasa:** en el wizard-of-oz se mide el costo facturado por mascota y por año con volumen real y se compara contra este cálculo. Si se aparta más de un 25%, se recalcula la regla de decisión.

## Resultados

### T1. recordatorios-whatsapp: recordatorios a mano por WhatsApp
- **Resultado:** `not run`. La prueba real no se corrió: la encuesta todavía no salió al campo (no hay pool de opt-in), la tabla de frecuencias no tiene la firma de un veterinario y la ventana no arranca antes del 2027-01-04.
- **Ensayo de la mecánica, 2026-12-14 (`synthetic`):** 3 personas sintéticas haciendo el rol (Camila Ferreyra, Héctor Giménez y Martín Rossi) y 5 recordatorios, en tiempo comprimido. Es un ensayo y no evidencia: no se compara contra el umbral y no anota ninguna creencia. Sirvió para corregir el material (M1 a M7, ya aplicados) y dejó dos cambios de diseño pendientes: D1, sumar el código de causa "no conocía el calendario", y D2, sumar "tiene sistema propio" como subsegmento direccional. Detalle en [ensayo.md](materials/t1-recordatorios-whatsapp/ensayo-2026-12-14/ensayo.md).

### T1p. recordatorios-whatsapp: piloto real de T1
- **Resultado:** `not run`. Arranca con el alta el 2026-12-28, después de las entrevistas. El resultado ya está fijado como `inconclusive` para la creencia: solo decide sobre el material.

### T2. recordatorios-whatsapp: quién paga
- **Resultado:** `not run`. Falta el material, y T2a depende del cierre de T1.

### T3. recordatorios-whatsapp: costo de la API de WhatsApp Business
- **Resultado:** `not run`. Falta el material.

## Decisión

Ninguna todavía: no hay resultados `real`. `recordatorios-whatsapp` sigue elegida para probar.
