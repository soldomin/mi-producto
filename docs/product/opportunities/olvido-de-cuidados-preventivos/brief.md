---
created: 2026-12-04 17:15
status: framed
segment: Dueños de perros y gatos que se ocupan solos de la salud preventiva de sus mascotas (vacunas, antiparasitarios, controles), sin un sistema confiable que les avise cuándo toca cada cosa
personas: none yet
---

# Oportunidad: los dueños de mascotas pierden el rastro de los cuidados preventivos

Los dueños de perros y gatos tienen que acordarse de varios vencimientos con frecuencias distintas: vacunas anuales, antiparasitarios cada 1 a 3 meses y controles de enfermedades crónicas. Esa información suele estar repartida entre la libreta sanitaria en papel, la memoria del dueño y la veterinaria. El resultado posible son atrasos que el dueño no nota hasta que es tarde.

## Segmento y personas

Todavía no hay personas creadas. Sub-segmentos que la investigación tiene que distinguir, porque probablemente sufran el problema con distinta intensidad:

- **Primer animal / adopción reciente:** no conoce el calendario de cuidados.
- **Varias mascotas:** varios calendarios que se cruzan.
- **Mascota con enfermedad crónica:** medicación y controles frecuentes, donde un olvido tiene más costo.
- **Dueño "resuelto" (persona negativa candidata):** su veterinaria le avisa por WhatsApp o lo maneja bien con el calendario del celular. Sirve para marcar el límite del problema.
- **Veterinaria (terciaria candidata):** no sufre el olvido, pero pierde consultas cuando el cliente no vuelve. Podría ser quien pague o quien distribuya la app.
- Falta: personas creadas a partir de evidencia de cada sub-segmento.

## Señales

| Señal | Procedencia | Fuente |
|---|---|---|
| Los dueños olvidan cuándo vencen las vacunas y los antiparasitarios | unverified | Idea original del producto (conversación del 2026-12-04) |
| Hay datos de salud (enfermedades existentes, entre otros) que el dueño quiere tener a mano | unverified | Idea original del producto |
| Hay apps de registro de mascotas en el mercado (a relevar: cuáles, cómo cobran, qué reseñas tienen) | unverified | Supuesto; se resuelve con la investigación secundaria |

Por ahora todas las señales están sin verificar. Es esperable en esta etapa: lo único que implica es que la agenda de investigación es larga.

## Outcome de negocio

Usuarios recurrentes: personas que cargan una mascota y vuelven cuando llega un aviso (ver `docs/product/overview.md`). Todavía no hay modelo de ingresos; las alternativas a evaluar son freemium, cobro a la veterinaria o alianzas con pet shops y laboratorios.

## Restricciones

- Producto nuevo, sin usuarios ni datos propios: la primera evidencia tiene que venir de afuera (mercado, encuestas, entrevistas).
- Datos de salud animal y datos personales del dueño: hay que revisar los requisitos de privacidad del país donde se lance.
- Contexto AFPM: el README dice que el brief del producto se entrega en clase. Si ese brief define el segmento o el outcome de otra manera, este documento se revisa.

## Creencias

Están registradas en `docs/product/overview.md`, que es el registro único.

- [opportunity: olvido-de-cuidados-preventivos] [value] Al menos 1 de cada 3 dueños de perro o gato tuvo, en los últimos 12 meses, una vacuna o un antiparasitario atrasado más de un mes, o no sabe cuándo le toca el próximo.
- [opportunity: olvido-de-cuidados-preventivos] [value] Los dueños a los que les pasa le dan importancia: lo cuentan como un problema (culpa, riesgo para el animal, un viaje o una guardería que no los aceptó) y no como un detalle sin consecuencias. Se confirma si al menos la mitad de los entrevistados con atraso cuenta una consecuencia concreta o cambió algo después.
- [opportunity: olvido-de-cuidados-preventivos] [value] Resolverlo genera uso recurrente (señal del outcome): al menos el 40% de quienes cargan una mascota sigue usando el producto a los 90 días.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño (B2C): al menos 1 de cada 10 dueños que usan el producto de forma recurrente paga un plan mensual equivalente a USD 2 o más (precio de referencia provisorio).
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria (B2B): al menos 1 de cada 5 clínicas contactadas acepta pagar un abono mensual equivalente a USD 20 o más (ticket provisorio) por recuperar las consultas que pierde, y la decisión la firma el dueño o administrador de la clínica.

## Agenda de investigación

| Creencia | Instrumento | Decisión que habilita | Para cuándo |
|---|---|---|---|
| [value] Los atrasos son frecuentes | 1. Investigación secundaria (`/research-market`): datos de cobertura de vacunación y de cumplimiento de la desparasitación, y reseñas de apps existentes | Saber si vale la pena encuestar o si hay que reformular el problema | 2026-12-11 |
| [value] Los atrasos son frecuentes | 2. Encuesta (`/design-survey`) a dueños de perros y gatos, con opt-in para entrevista | Elegir el sub-segmento donde el problema es más intenso | 2026-12-18 |
| [value] Al dueño le importa | 3. Entrevistas (`/design-interview`) a quienes dieron opt-in, priorizando a los "resueltos" y a los que tuvieron atrasos | Saber qué usan hoy y contra qué compite la app; insumo para `/explore-solutions` | 2026-12-23 |
| [value] Uso recurrente | Benchmark de retención de apps parecidas (secundaria). Después, la métrica de retención en el prototipo | Saber si el problema vuelve con la frecuencia suficiente para sostener el outcome | 2026-12-23 (benchmark) |
| [viability] Pagador dueño (B2C) | Precios y planes pagos de apps parecidas (secundaria) para fijar el precio de referencia. Después, conversión a pago en una prueba sin producto ("fake door") con dueños que usan el prototipo | Decidir si vale la pena un modelo freemium para dueños | 2026-12-23 (precios) |
| [viability] Pagador veterinaria (B2B) | Conversaciones con clínicas: cuántos clientes no vuelven, cuánto les cuesta, qué hacen hoy para recuperarlos, qué rango de abono mensual aceptarían y quién firma la decisión | Decidir si el negocio es B2C, B2B o ambos | 2026-12-23 |

## Ideas candidatas (sin evaluar)

Son soluciones que aparecieron al plantear la oportunidad. Quedan anotadas y van a competir en `/explore-solutions`; ninguna está aprobada.

- App con la ficha de salud de la mascota y notificaciones de vencimiento (la idea original de PetCare AI).
- Cargar la libreta sanitaria sacándole una foto: la AI lee las vacunas y las fechas y arma el calendario sola (posible lugar real para la "AI").
- Recordatorios por WhatsApp, sin instalar ninguna app.
- Herramienta para que la veterinaria mande recordatorios a sus clientes.
- Calendario compartido de la mascota entre los miembros de la familia.

### Preguntas de solución para cuando se exploren alternativas

Estas dudas dependen de qué solución se elija. Se van a registrar como creencias `[feature: {slug}] [usability]` o `[feasibility]` de la alternativa que corresponda, no a nivel producto.

- [usability] Cargar el historial inicial es la barrera principal: si cargar una mascota con su historial lleva más de 5 minutos, menos de la mitad de quienes empiezan lo termina. (Aplica a cualquier alternativa con carga manual.)
- [usability] Los usuarios aceptan y responden los avisos: al menos el 70% da permiso de notificaciones y al menos el 50% de los avisos de vencimiento termina en una acción (marcar como hecho, pedir turno, posponer). (Aplica a la app con notificaciones; para WhatsApp cambia la pregunta.) Prueba: medir las notificaciones en un prototipo; refuta si menos del 50% de los vencimientos termina en una acción.
- [feasibility] Una AI puede leer una foto de la libreta sanitaria: extrae la vacuna o el antiparasitario y la fecha con al menos 90% de acierto en una muestra de 30 libretas reales. (Aplica solo a la carga desde una foto.) Prueba: benchmark a ciegas con 30 libretas reales variadas (distintas veterinarias, letra a mano, stickers de vacuna); refuta si el acierto en vacuna y fecha es menor al 90%.
