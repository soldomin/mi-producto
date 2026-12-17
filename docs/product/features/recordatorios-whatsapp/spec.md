# Recordatorios de vacunas y antiparasitarios por WhatsApp
created: 2026-12-16 09:29

## Problema

Los dueños se enteran de que se pasó la vacuna o el antiparasitario por las consecuencias: pulgas, una guardería que no acepta al animal o una dosis comprada dos veces. Entre el 46% y el 51% olvidó el antiparasitario en el último año, y las compras cubren de 3 a 6 de los 12 meses recomendados (`secondary`, sin datos argentinos). El olvido no es la única causa del atraso: el 51% posterga al veterinario por costo y entre el 44% y el 49% no le ve la necesidad (`secondary`). Por eso un aviso puede resolver solo una parte.

> Evidencia: "apareció con pulgas", tres semanas tarde, y tuvo que fumigar el departamento — Camila Ferreyra (`synthetic`), `personas/camila-ferreyra.md`
> Evidencia: los recordatorios del veterinario le llegan "a veces por WhatsApp, a veces no" — Héctor Giménez (`synthetic`, paráfrasis), `personas/hector-gimenez.md`
> Evidencia: frecuencia del olvido, costo y "no le veo la necesidad" — `evidence/research/2026-12-05-0938-olvido-de-cuidados-preventivos.md` (`secondary`)

Todavía no hay evidencia `real`: las entrevistas y la encuesta no salieron al campo, y ninguna prueba de solución se corrió.

## Para quién

- **Camila Ferreyra** (primaria). Adoptó su primer perro, no le avisa nadie y no conocía el calendario de cuidados. Es el caso donde un aviso a tiempo tiene más para cambiar.
- **Héctor Giménez** (primaria). Prefiere WhatsApp a cualquier app, tiene dos animales con calendarios que se cruzan y el aviso de su veterinaria no es confiable. Es quien pone a prueba el alta por chat.
- **Fuera de alcance: Martín Rossi** (negativa). Ya le avisa la veterinaria y tiene una alarma propia. Si el producto empieza a diseñarse para él, se está diseñando para la persona equivocada.

## Versión que describe este spec

La que sigue a T1 si T1 pasa: un **wizard-of-oz** donde el dueño completa el alta **solo, por chat**, y los recordatorios salen de forma **semiautomática** (el sistema calcula y arma los envíos, y una persona del equipo los revisa antes de mandarlos). El recordatorio, las opciones de respuesta, el "sin segundo aviso" y el mensaje del día 8 son los mismos que en T1. Lo que cambia respecto de T1 es quién hace el alta y quién manda los avisos (ver *Probado antes del spec*).

## Recorrido

El recorrido está armado con la persona sintética y con el material de T1. Ningún paso fue observado en una persona real, y el paso 1 (cómo llega Camila al número) es `assumption`: no hay evidencia del canal de adquisición.

1. **Disparador.** Camila acaba de pasar por el episodio de las pulgas, o se entera de que la guardería de verano le va a pedir el carnet al día. Alguien le pasa el número de WhatsApp (*cómo: `assumption`*).
2. **Consentimiento.** Escribe al número. Antes de cualquier pregunta, recibe qué datos se piden, para qué, quién los ve, cuándo se borran y cómo pedir la baja. Responde SÍ.
3. **Carga de Toto.** Contesta una pregunta por mensaje: nombre, especie, edad, última vacuna, último antiparasitario y si tiene la próxima fecha en la libreta. La libreta del refugio no la entiende: responde "no sé" a la vacuna y nadie le inventa una fecha. La pipeta sí la sabe ("el 20 de noviembre, más o menos").
4. **Cierre del alta.** Le confirman qué cuidados van a tener aviso y cuáles no (la vacuna queda sin aviso porque no hay fecha base, y le dicen que la consulte con su veterinario). No tiene que instalar nada.
5. **Silencio.** Durante semanas no recibe nada: ni promociones ni contenido extra.
6. **Recordatorio.** Tres días antes de que venza la pipeta le llega un mensaje con qué toca, cuándo y para qué sirve, en una línea. **Acá llega el valor:** se entera antes, y no por las pulgas.
7. **Respuesta.** Responde "2. Saqué turno o lo compré" y compra la pipeta. Recibe "Anotado." y nada más.
8. **Resultado.** Toto tiene la pipeta en fecha. El próximo vencimiento queda calculado y Camila vuelve a recibir el aviso el mes siguiente sin haber hecho nada para que pase. Ese segundo aviso es el que dice si se volvió una costumbre (el outcome).

## Historias críticas

### Darse de alta solo por chat
Como Camila Ferreyra, quiero cargar a Toto respondiendo unas preguntas por WhatsApp, sin instalar nada ni hablar con una persona, para que me avisen cuando le toca algo.

Criterios de aceptación:
- [ ] Antes de la primera pregunta de carga, el chat muestra el consentimiento (datos, uso, quién los ve, borrado a 30 días de la baja, cómo pedir la baja) y no sigue sin un SÍ explícito.
- [ ] Las preguntas llegan de a una, y la siguiente sale recién cuando hay respuesta.
- [ ] Si responde "no sé" a una fecha, el sistema la guarda como `no sabe` y no la estima.
- [ ] Un cuidado con la última fecha en `no sabe` y sin próxima fecha en la libreta no recibe recordatorio, y al cierre del alta el chat le dice cuál quedó sin aviso.
- [ ] Al cierre del alta, el chat lista qué cuidados de cada mascota van a tener aviso.
- [ ] Si escribe BAJA en cualquier momento, recibe la confirmación y no le llega ningún mensaje más.

Se apoya en: material de T1 (`02-guion-alta.md`), creencia `[usability]` de la carga por chat. Sin insight `real`.

### Recibir el aviso antes del vencimiento
Como Camila Ferreyra, quiero recibir un mensaje unos días antes de que le toque la pipeta a Toto, que me diga qué toca y para qué sirve, para enterarme antes y no por las consecuencias.

Criterios de aceptación:
- [ ] Cada vencimiento genera un único mensaje, enviado 3 días antes de la fecha.
- [ ] El mensaje usa la plantilla fija de T1: nombre del dueño, fecha, nombre de la mascota, cuidado, la línea "para qué sirve" y las cuatro opciones de respuesta.
- [ ] La línea "para qué sirve" sale de la tabla de frecuencias firmada por un veterinario matriculado. Sin la firma, no sale ningún aviso calculado con la tabla.
- [ ] En los 7 días siguientes no sale un segundo aviso por el mismo vencimiento.
- [ ] Ningún mensaje incluye productos, marcas, pet shops, turnos ni promociones.

Se apoya en: propuesta de valor de `solutions.md`, material de T1 (`04-mensajes.md`, `03-tabla-frecuencias.md`). Persona Camila (`synthetic`).

### Responder qué hice
Como Camila Ferreyra, quiero contestar con un número si ya lo hice, si saqué turno o si lo paso para otra fecha, para que quede anotado y no me vuelvan a preguntar.

Criterios de aceptación:
- [ ] Las respuestas 1 y 2 reciben "Anotado." y nada más.
- [ ] La respuesta 3 con fecha recibe "Anotado, {fecha}". Sin fecha, recibe una sola repregunta por la fecha.
- [ ] Una respuesta 4 o un texto libre recibe "Gracias por contarnos". Una consulta de salud recibe "Para eso lo mejor es consultarlo con tu veterinario", sin recomendación.
- [ ] A quien no respondió nada en 7 días le llega el día 8 una sola pregunta ("¿Pudiste darle…? Si no, ¿qué pasó?"), y si no contesta no se le vuelve a preguntar.
- [ ] Después de una respuesta 1 o 2, el próximo vencimiento de ese cuidado queda calculado y programado.
- [ ] Una respuesta 3 con fecha queda anotada y no genera un aviso nuevo en esa fecha (igual que en T1, que no midió un segundo aviso).

Se apoya en: material de T1 (`04-mensajes.md`). La reprogramación después de una respuesta 1 o 2 es nueva respecto de T1: la cubre la creencia de que la acción se sostiene (ver *Supuestos*).

### Varias mascotas con calendarios distintos
Como Héctor Giménez, quiero que cada aviso diga a cuál de mis dos animales le toca y qué, para no confundir los papeles de la gata con los del perro.

Criterios de aceptación:
- [ ] El alta repite la carga para cada mascota propia. Los animales en tránsito o de refugio no se cargan.
- [ ] Cada cuidado de cada mascota tiene su propio recordatorio, con el nombre de la mascota en el mensaje.
- [ ] Si un cuidado no aplica por indicación del veterinario ("con ella no hace falta"), queda como `no_aplica_vet` y no genera recordatorio.
- [ ] Si dos vencimientos caen el mismo día, salen dos mensajes separados, uno por mascota y cuidado.
- [ ] Una respuesta en audio se procesa igual que un texto.

Se apoya en: persona Héctor (`synthetic`), ensayo de T1 (`synthetic`: audios, `no_aplica_vet`, dos animales).

## Hipótesis

Creemos que los dueños que hoy no reciben aviso de nadie, como Camila, van a aplicar, comprar o sacar turno para la vacuna o el antiparasitario cuando les llegue el recordatorio por WhatsApp, y que lo van a seguir haciendo en los recordatorios siguientes, porque lo que les falta es enterarse a tiempo y no la plata ni las ganas.

Nos equivocamos si:
- menos del 50% de los recordatorios termina en una acción declarada dentro de los 7 días, sin segundo aviso; o
- entre los dueños que actuaron con el primer recordatorio, menos del 50% de sus segundos y terceros recordatorios termina en una acción declarada; o
- menos de la mitad de quienes empiezan el alta por chat la terminan.

## Alternativas consideradas

Exploradas en: `docs/product/opportunities/olvido-de-cuidados-preventivos/solutions.md`
- `recordatorios-veterinaria` — parked: vuelve combinada con esta (la clínica paga, el aviso llega por WhatsApp) si al menos 1 de cada 5 clínicas paga USD 20 o más.
- `plan-al-calendario` — parked: su "para qué sirve" ya está en el recordatorio. Vuelve si "no conocía el calendario" resulta la causa principal.
- `app-ficha-ia` — discarded: la alternativa con más evidencia `secondary` en contra (mucha oferta sin tracción, retención y pago bajos).
- `envio-antiparasitario` — parked: vuelve si el costo no es la causa del atraso y aparece un socio comercial.
- `tarjeta-proxima-dosis` — parked: queda como piso de comparación, porque T1 registra quién tiene la fecha a la vista.

## Probado antes del spec

Probado en: `docs/product/opportunities/olvido-de-cuidados-preventivos/solution-tests.md`
- **riskiest belief not tested (declared).** Este spec se escribió el 2026-12-16, antes de correr T1, por decisión del equipo.
- T1 recordatorios a mano por WhatsApp (concierge) — `not run` · la creencia `[value]` del 50%. Cuando corra, cubre el recordatorio, las respuestas y la acción medida. **No cubre lo que este spec cambia:** el alta la hace el dueño solo por chat y no una persona del equipo, y el envío es semiautomático. Esa parte queda bajo la creencia `[usability]` y la prueba el wizard-of-oz.
- Ensayo de la mecánica de T1, 2026-12-14 — `synthetic`, rehearsal · no es evidencia. Corrigió el material y dejó dos cambios de diseño abiertos: D1 (causa "no conocía el calendario") y D2 (una acción declarada no es lo mismo que una acción causada por el aviso, en quien ya tiene un sistema propio).
- T1p piloto real con fechas de libreta — `not run` · resultado fijado `inconclusive`, solo decide sobre el material.
- T2 quién paga — `not run` · creencias `[viability]` de pagador dueño y pagador clínica.
- T3 costo de la API de WhatsApp Business — `not run` · creencia `[feasibility]` del costo por mascota y por año. Es condición para arrancar el wizard-of-oz.

Métricas: `docs/product/features/recordatorios-whatsapp/metrics.md`

## Fuera de alcance

No es una app, no guarda el historial completo (eso es `historial-no-disponible`), no lee la libreta con IA, no saca turnos, no vende productos, no manda promociones y no cubre animales en tránsito ni de refugio.

## Supuestos

Todos registrados en `docs/product/overview.md`, sin verificar:
- [feature: recordatorios-whatsapp] [value] Al menos el 50% de los recordatorios de vencimiento enviados por WhatsApp termina en una acción declarada (aplicó, sacó turno, compró o pospuso con fecha) dentro de los 7 días. *La más riesgosa; T1 sin correr.*
- [feature: recordatorios-whatsapp] [usability] Cargar una mascota por chat (especie, edad y últimas fechas) lleva menos de 5 minutos, y al menos la mitad de quienes empiezan termina la carga. *En esta versión el alta es sin operador: lo prueba el wizard-of-oz.*
- [feature: recordatorios-whatsapp] [feasibility] El costo de enviar los recordatorios por la API de WhatsApp Business, por mascota y por año, entra en el precio que pague quien termine pagando (dueño o clínica). *T3.*
- [product] [value] Hoy los dueños no tienen un sistema que les avise: menos de la mitad recibe recordatorios de su veterinaria o usa un calendario o alarma.
- [product] [value] El producto genera uso recurrente: al menos el 30% de quienes cargan una mascota sigue usándolo a los 90 días.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño (B2C), USD 2 o más por mes. *T2a.*
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria (B2B), USD 20 o más por mes. *T2b.*
- [feature: recordatorios-whatsapp] [value] La acción se sostiene: entre los dueños que actuaron con el primer recordatorio, al menos el 50% de sus segundos y terceros recordatorios termina en una acción declarada dentro de los 7 días. — Prueba: wizard-of-oz (30 dueños o más, 3 meses); refuta si queda por debajo del 50%. *Registrada el 2026-12-16.*
- [feature: recordatorios-whatsapp] [feasibility] El sistema calcula los vencimientos a partir de la tabla de frecuencias firmada y de las respuestas del alta sin errores de fecha: en una revisión manual de los primeros 50 recordatorios programados, ninguno tiene una fecha que contradiga la tabla o la libreta. — Prueba: revisión del operador al inicio del wizard-of-oz; refuta con un solo error de fecha. *Registrada el 2026-12-16.*
