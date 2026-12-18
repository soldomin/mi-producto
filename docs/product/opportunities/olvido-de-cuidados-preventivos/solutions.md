---
created: 2026-12-10 12:00
opportunity: olvido-de-cuidados-preventivos
status: chosen
chosen: recordatorios-whatsapp
tests: docs/product/opportunities/olvido-de-cuidados-preventivos/solution-tests.md
---

# Soluciones para: los dueños de mascotas pierden el rastro de los cuidados preventivos

## Qué dice la evidencia hoy

- **Ninguna creencia de la oportunidad se movió.** La encuesta está lista para piloto y todavía no salió al campo. Las entrevistas tampoco empezaron. No hay evidencia `real` ni `survey`.
- **La frecuencia del atraso tiene apoyo `secondary`, sin datos argentinos.** El 46% de los dueños de perros y el 51% de los de gatos olvidaron el antiparasitario en el último año. Las compras de antiparasitario cubren de 3 a 6 de los 12 meses recomendados. Fuente: `evidence/research/2026-12-05-0938-olvido-de-cuidados-preventivos.md`.
- **El olvido no es la única causa (`secondary`).** El 51% demoró o evitó al veterinario por costo, y el 44–49% no ve la necesidad. Un aviso resuelve solo una parte, y la causa del atraso sigue abierta (meta 3 de la guía de entrevistas).
- **Hay mucha oferta de "libreta digital + recordatorios" y de lectura de libretas con IA, sin tracción visible.** En general, el dueño no paga los recordatorios: los pagan la clínica, el laboratorio o la cadena (`secondary`, mismo archivo).
- **Lo que no se usa acá:** el set de `notas/ensayo/` son respuestas inventadas para practicar el análisis. No entra en ningún juicio de este archivo.

## Línea de base: qué hacen hoy

`assumption`, armada con fuentes `secondary` y `synthetic`. Todavía no la midió ninguna fuente real.

- **Memoria y libreta en papel.** Siguen siendo lo mayoritario, según una nota promocional sin muestra (`secondary`). Cuando falla, el dueño se entera por las consecuencias: "apareció con pulgas" (Camila Ferreyra, `synthetic`).
- **El WhatsApp de la veterinaria, cuando la veterinaria lo manda.** El software existe (VetPaw, Zuvet, Clicvet), pero no se sabe cuántas clínicas lo usan (`secondary`). En algunas clínicas lo manda a mano la recepcionista y en temporada alta se corta (Dra. Sosa, `synthetic`). A Héctor "a veces le llega, a veces no" (`synthetic`).
- **Una alarma o un evento en el calendario.** Martín la usa para la pipeta y a Héctor se la configuró la hija (`synthetic`). Cuántos lo hacen: desconocido (`secondary`).
- **Planilla compartida y grupos de WhatsApp** en redes de rescate (Lucía, `synthetic`).

**Qué la verifica:** Q4 a Q6b de la encuesta y la meta 2 de la guía de entrevistas. Es lo primero que hay que contrastar: si a la mayoría ya le avisa la veterinaria, cualquier alternativa de aviso compite contra algo que funciona (ver Martín Rossi, persona negativa).

## Alternativas

### A1. Recordatorios por WhatsApp al dueño, sin app (`recordatorios-whatsapp`)

El dueño se anota por WhatsApp y responde algunas preguntas: especie, edad y cuándo fue la última vacuna y el último antiparasitario. Después recibe un mensaje unos días antes de cada vencimiento, con qué toca y para qué sirve, y puede responder "hecho", "posponer" o "no sé". Ataca el olvido y, con el "para qué sirve", una parte del "no conocía el calendario".
- **Para quién:** Camila Ferreyra (primary) y Héctor Giménez (primary, prefiere WhatsApp a cualquier app).
- **Reemplaza:** la memoria, la libreta y la alarma propia.
- **Por qué cuenta como la más chica:** la primera versión se puede correr a mano (concierge), sin construir nada.

### A2. Recordatorios enviados por la veterinaria (`recordatorios-veterinaria`)

Una herramienta para que la clínica mande recordatorios automáticos a sus clientes con los datos que ya tiene. El mecanismo es delegar: la clínica carga y avisa, y el dueño no hace nada.
- **Para quién:** la Dra. Verónica Sosa (tertiary, la pagadora) y, a través de ella, sus clientes.
- **Reemplaza:** el WhatsApp manual de la recepcionista.
- **Límite:** no ve los antiparasitarios que se compran en el pet shop.

### A3. Plan de cuidados que se agrega al calendario propio (`plan-al-calendario`)

Un generador de una sola vez, que casi no es software: el dueño indica especie, edad y fechas, y recibe un plan explicado (qué toca, cada cuánto y por qué) que se agrega al calendario que ya usa, como Google Calendar o el del teléfono. El mecanismo es sacar la necesidad de un servicio nuevo: el aviso queda en una herramienta que el dueño ya tiene.
- **Qué ataca:** sobre todo "no conocía el calendario" (Camila y el pretest de la guía, `synthetic`) y la falta de información (75% "quiere información más clara", `secondary`).

### A4. App con ficha de salud y carga desde una foto de la libreta (`app-ficha-ia`)

La idea original de PetCare AI: una app con la ficha de cada mascota. La IA lee una foto de la libreta y arma el calendario, y la app manda notificaciones. El mecanismo es automatizar la carga de datos, que es la queja principal en las reseñas de apps parecidas.
- **Para quién:** Camila (alfabetización digital alta).
- **Reemplaza:** la libreta y las apps de carga manual.

### A5. Envío programado del antiparasitario (`envio-antiparasitario`)

El pet shop o el laboratorio manda la pipeta o la pastilla cuando toca, con un débito automático. El mecanismo es cambiar la regla: no hace falta acordarse porque la dosis llega sola. Ataca solo el antiparasitario, que es la parte del problema con más evidencia `secondary`.
- **Para quién:** Martín y Héctor ya compran de forma recurrente.

### A6. Tarjeta con la próxima fecha, sin software (`tarjeta-proxima-dosis`)

Agregada el 2026-12-10 por la devolución docente, para tener en el set una alternativa sin software. En la consulta, o al comprar el antiparasitario, el dueño recibe una tarjeta o un imán con la próxima fecha de cada cuidado escrita a mano, para pegar en la heladera o en la libreta. El mecanismo es un recordatorio físico que está a la vista en la casa todos los días, sin registro, sin servicio y sin teléfono.
- **Para quién:** Héctor (alfabetización digital baja), y en general quien no quiere sumar nada al teléfono.
- **Reemplaza:** la memoria y la fecha anotada dentro de la libreta, que nadie ve hasta que la abre.
- **Para qué sirve en la comparación:** es el piso de esfuerzo contra el workaround. Si A1 no rinde claramente más que una tarjeta en la heladera, el WhatsApp suma poco.
- **Límite:** depende de que alguien escriba la fecha (la clínica o el pet shop) y de que el dueño la mire. No se sabe cuántas veterinarias ya entregan algo así: se puede preguntar en las conversaciones con clínicas (M3, "qué hacen hoy").

**Variación descartada como alternativa:** el calendario compartido entre los miembros de la familia usa el mismo mecanismo que A1 o A4, con más funciones encima. La coordinación entre personas queda como dato para el diseño, no como alternativa.

## Comparación

A1 y A2 son el mismo mecanismo (un recordatorio que le llega al dueño) con distinto operador y pagador. Se comparan así: en deseabilidad y factibilidad se parecen, y la diferencia real está en la columna de viabilidad (quién paga) y en quién mantiene los datos cargados. Por eso T2 prueba la combinación de las dos (la clínica paga, el aviso llega por WhatsApp).

| Alternativa | Mecanismo · quién opera · quién paga | Deseable | Factible | Viable | Creencia más riesgosa |
|---|---|---|---|---|---|
| A1 `recordatorios-whatsapp` | **Recordatorio** (familia de A2) · opera el equipo, le llega al dueño · paga: abierto (dueño o clínica) | mixed (`secondary`, research 2026-12-05; `synthetic`, Camila y Héctor). Pain evidenced, relief not tested. Que el olvido sea solo una parte de la causa limita el alivio | to check with tech. Restricciones de la API de WhatsApp Business a verificar: **opt-in** explícito del dueño antes del primer aviso; los avisos los inicia el negocio, así que fuera de la ventana de 24 h solo se pueden mandar **plantillas aprobadas por Meta** (texto fijo con variables); **costo por mensaje** según la categoría de la plantilla (recordatorio como "utilidad", no "marketing"); y un número verificado del negocio. En T1 no aplica porque el concierge se hace a mano | mixed. Encaja con el outcome (vuelve cuando llega el aviso), pero el dueño no suele pagar recordatorios (`secondary`). **Pagador: `assumption` crítica, se refuta en paralelo a T1 (T2)** | Al menos la mitad de los recordatorios termina en una acción: si el dueño recibe el aviso y no hace nada (por plata o porque no le ve la necesidad), el aviso no resuelve el atraso |
| A2 `recordatorios-veterinaria` | **Recordatorio** (familia de A1) · opera la clínica, le llega al dueño · paga: la clínica | mixed (`secondary`: el software existe y se vende; `synthetic`: la Dra. Sosa lo quiere y abandonó uno porque no terminó de cargar los datos). Pain evidenced, relief not tested | to check with tech (cómo entran los datos de fichas en papel o de sistemas viejos) | mixed (`secondary`: VetPaw cobra ~USD 21 y GVET USD 20–25, pero por la gestión completa, con competidores gratis). Lo usa la clínica: el outcome de dueños recurrentes se cumple solo de forma indirecta | Al menos 1 de cada 5 clínicas paga USD 20 o más por recordatorios solos y mantiene los datos cargados (la creencia B2B de la oportunidad, más la carga) |
| A3 `plan-al-calendario` | Información + calendario propio · el dueño, una sola vez · paga: nadie | mixed (`secondary`: el 49% no sabe para qué sirven las vacunas y el 75% pide información; `synthetic`: pretest). Pain evidenced, relief not tested | to check with tech (el contenido necesita validación veterinaria) | weak (`assumption`). Se usa una vez y no hay uso recurrente ni pagador. Solo sirve como puerta de entrada | Quien recibe el plan lo agrega a su calendario y aplica la próxima dosis en fecha sin otro aviso |
| A4 `app-ficha-ia` | Automatizar la carga (app + IA) · el dueño · paga: el dueño | weak (`secondary`). Hay muchas apps con lectura de libretas por IA sin tracción, y la creencia de producto "la AI hace elegir PetCare AI" quedó contradicha de forma indirecta | to check with tech (el benchmark de 30 libretas reales con 90% de acierto ya está planteado en el brief) | weak (`secondary`). Freemium convierte 2–4%, el mejor benchmark de retención en salud es 36% a 90 días y el dueño no paga recordatorios | Al menos el 30% de quienes cargan una mascota sigue usando la app a 90 días y la IA es la razón por la que la eligen |
| A5 `envio-antiparasitario` | Cambiar la regla (la dosis llega sola) · pet shop o laboratorio · paga: el dueño, por la dosis | unknown (no hay evidencia sobre compras programadas; el costo como causa del atraso, 51% `secondary`, juega en contra) | to check with tech, y depende de un socio (pet shop o laboratorio) | mixed (`assumption`: comisión por venta; los laboratorios ya financian recordatorios, `secondary`) | Al menos 1 de cada 5 dueños que compra antiparasitario acepta un débito automático por la dosis |
| A6 `tarjeta-proxima-dosis` | Señal física en la casa, sin software · la clínica o el pet shop · paga: nadie | unknown (`assumption`). Es pasiva: avisa solo si el dueño la mira, y no ataca ni la plata ni el "no le veo la necesidad" | alta, sin tecnología (`assumption`). Depende de que la clínica o el pet shop la complete en cada visita o compra | weak (`assumption`). No genera uso recurrente medible ni tiene pagador propio; a lo sumo, material promocional de un laboratorio | Quien tiene la tarjeta a la vista aplica la próxima dosis en fecha sin ningún otro aviso |

## Decisión

**Elegida para probar: A1, `recordatorios-whatsapp`.** La eligió Claude a pedido del equipo el 2026-12-10, con la evidencia de arriba. Es una elección para probar, no para construir.

**Por qué esta:**
- Es la única que prueba lo central de la oportunidad (si un aviso a tiempo cambia lo que hace el dueño) por el canal que el segmento ya usa, y se puede probar a mano, sin construir nada.
- A4, la idea original, tiene la evidencia `secondary` más en contra de las seis (mucha oferta sin tracción, retención y pago por debajo de las creencias).
- A2 tiene el mejor indicio de pagador, pero depende de las conversaciones con clínicas, que ya están en la agenda (2026-12-23). Si ahí aparece un pagador, A1 y A2 se pueden combinar: la clínica paga y el aviso llega por WhatsApp.

**Qué queda abierto:** que A1 resulte viable. Si el dueño no paga y ninguna clínica quiere pagar, A1 puede funcionar para el usuario y no sostener el negocio. Por eso el pagador se prueba en paralelo a T1, en T2 ([solution-tests.md](solution-tests.md)): una oferta de pago real al cierre del concierge (dueño) y una conversación de compra con las clínicas (A1 + A2). El wizard-of-oz no arranca sin ese resultado.

## A probar

- **A1:** "Al menos el 50% de los recordatorios de vencimiento enviados por WhatsApp termina en una acción declarada (aplicó, sacó turno, compró o pospuso con fecha) dentro de los 7 días." Es la creencia que la mata: si el dueño recibe el aviso y no actúa, el atraso no venía del olvido y ningún canal de aviso lo resuelve. Diseñada en [solution-tests.md](solution-tests.md), T1 (concierge, 2026-12-10). Antes de T1 va T1p (2026-12-14), un piloto real con 4 a 6 entrevistados y solo con fechas de libreta. Su resultado está fijado como `inconclusive` y solo decide sobre el material.
- **A1, pagador (en paralelo):** las dos creencias `[viability]` de la oportunidad (dueño a USD 2 por mes, clínica a USD 20 por mes). Diseñada en [solution-tests.md](solution-tests.md), T2 (2026-12-10).
- **A1, costo del canal (en paralelo):** la creencia `[feasibility]` sobre el costo de la API de WhatsApp Business por mascota y por año. Diseñada en [solution-tests.md](solution-tests.md), T3 (prueba técnica a cargo de tecnología, 2026-12-14).

## Propuesta de valor: `recordatorios-whatsapp`

- **Dolor que alivia:** el antiparasitario o la vacuna se pasa y el dueño se entera por las consecuencias, como las pulgas, una guardería que no lo acepta o una dosis comprada dos veces (Camila y Héctor, `synthetic`; 46–51% olvidó el antiparasitario, `secondary`).
- **Lo que gana:** un mensaje en el WhatsApp que ya usa, unos días antes de cada vencimiento, que dice qué toca y para qué sirve. No tiene que instalar nada ni acordarse de nada.
- **Reemplaza:** la memoria, la libreta en papel y la alarma que tiene que configurar alguien. Cambiaría porque eso le cuesta enterarse tarde, mientras que el mensaje le llega antes. Donde la veterinaria ya avisa bien, no reemplaza nada (ese es el límite de Martín Rossi).
- **A propósito, no hace:** no es una app, no guarda el historial completo (eso es `historial-no-disponible`), no lee la libreta con IA, no saca turnos, no vende productos y no cubre animales en tránsito ni refugios.

## Creencias

- [opportunity: olvido-de-cuidados-preventivos] [value] Al menos 1 de cada 3 dueños de perro o gato tuvo, en los últimos 12 meses, una vacuna o un antiparasitario atrasado más de un mes, o no sabe cuándo le toca el próximo. *(registrada)*
- [opportunity: olvido-de-cuidados-preventivos] [value] Los dueños a los que les pasa le dan importancia. *(registrada)*
- [product] [value] El producto genera uso recurrente: al menos el 30% sigue usándolo a los 90 días. *(registrada)*
- [feature: recordatorios-whatsapp] [value] Al menos el 50% de los recordatorios de vencimiento enviados por WhatsApp termina en una acción declarada (aplicó, sacó turno, compró o pospuso con fecha) dentro de los 7 días. Refuta si es menos del 50%. *(registrada, la más riesgosa)*
- [feature: recordatorios-whatsapp] [usability] Cargar una mascota por chat (especie, edad y últimas fechas) lleva menos de 5 minutos, y al menos la mitad de quienes empiezan termina la carga. Refuta si termina menos de la mitad. *(registrada)*
- [feature: recordatorios-whatsapp] [feasibility] El costo de enviar los recordatorios por la API de WhatsApp Business por mascota y por año entra en el precio que pague quien termine pagando (dueño o clínica). *To check with tech*: hoy no hay cifra. *(registrada)*

Las creencias `[feature]` se registraron en `overview.md` el 2026-12-10.

## Descartadas o en pausa

- **A2 `recordatorios-veterinaria` — parked.** Vuelve si las conversaciones con clínicas muestran que al menos 1 de cada 5 paga USD 20 o más por recordatorios solos. En ese caso se evalúa combinarla con A1 (la clínica paga y el aviso llega por WhatsApp).
- **A3 `plan-al-calendario` — parked.** Vuelve si en las entrevistas "no conocía el calendario" resulta la causa principal del atraso. Su contenido ("para qué sirve") ya entra en los mensajes de A1.
- **A4 `app-ficha-ia` — discarded,** al menos como producto principal: es la alternativa con más evidencia `secondary` en contra. La lectura de la libreta con IA puede volver como forma de carga dentro de A1 si la carga por chat falla, o dentro de `historial-no-disponible`.
- **A5 `envio-antiparasitario` — parked.** Vuelve si en las entrevistas aparece que el dueño compra el antiparasitario siempre en el mismo lugar y el costo no es la causa del atraso. Requiere un socio comercial.
- **A6 `tarjeta-proxima-dosis` — parked.** Queda como piso de comparación: en T1 se registra quién ya tiene la próxima fecha a la vista, para ver si el WhatsApp rinde más que eso. Vuelve como alternativa si en T1 los que tienen la fecha a la vista actúan tanto como los que reciben el mensaje, o si las clínicas muestran que ya la entregan y funciona.

## Resultado

*(Se completa con `/analyze-solution-tests`.)*
