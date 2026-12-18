---
created: 2026-12-04 17:15
status: framed
segment: Dueños de perros y gatos que se ocupan solos de la salud preventiva de sus mascotas (vacunas, antiparasitarios, controles), sin un sistema confiable que les avise cuándo toca cada cosa
personas: camila-ferreyra, hector-gimenez, lucia-benitez, martin-rossi, dra-veronica-sosa
---

# Oportunidad: los dueños de mascotas pierden el rastro de los cuidados preventivos

Los dueños de perros y gatos tienen que acordarse de varios vencimientos con frecuencias distintas: vacunas anuales, antiparasitarios cada 1 a 3 meses y controles de enfermedades crónicas. El resultado posible son atrasos que el dueño no nota hasta que es tarde.

**Alcance (acotado el 2026-12-09).** Esta oportunidad cubre solo los atrasos: que una vacuna, un antiparasitario o un control se aplique tarde o que el dueño no sepa cuándo toca. Tener el historial a mano cuando se lo piden (guardia, cambio de veterinaria, guardería, viaje, adopción) es un problema distinto y vive en la oportunidad hermana [historial-no-disponible](../historial-no-disponible/brief.md), con su propia evidencia y sus propios umbrales.

## Segmento y personas

- **Camila Ferreyra** (primary): lo sufre. Primer animal: no conoce el calendario y ya se le pasó una pipeta tres semanas.
- **Héctor Giménez** (primary): lo sufre, con más costo. Dos animales con calendarios que se cruzan, uno con enfermedad crónica; una vez compró dos veces la misma vacuna.
- **Lucía Benítez** (secondary): lo sufre de otra forma. Muchos animales de paso; su atraso viene de la coordinación entre voluntarias. En la encuesta se analiza aparte.
- **Martín Rossi** (negative): no lo sufre. La veterinaria le avisa por WhatsApp. Marca el límite del problema.
- **Dra. Verónica Sosa** (tertiary): no lo sufre, pero pierde consultas cuando el cliente no vuelve. Informa la creencia de viabilidad B2B, no la de valor.
- Falta: un dueño "promedio", con una sola mascota adulta y sana, que no sea ni novato ni resuelto. Es el grueso del segmento y ninguna persona lo representa.

## Señales

| Señal | Procedencia | Fuente |
|---|---|---|
| Los dueños olvidan cuándo vencen las vacunas y los antiparasitarios | unverified | Idea original del producto (conversación del 2026-12-04) |
| 46% de los dueños de perros y 51% de los de gatos olvidaron el antiparasitario en el último año (15 países, sin Argentina; financiado por un fabricante) | secondary | `evidence/research/2026-12-05-0938-olvido-de-cuidados-preventivos.md` |
| Las compras de antiparasitarios cubren de 3 a 6 de los 12 meses recomendados (EE. UU., autores de Merck/MSD) | secondary | ídem |
| El olvido no es la única causa: 51% demoró o evitó el veterinario por costo y 49% no tiene claro para qué sirven las vacunas (Reino Unido) | secondary | ídem |
| "Menos del 50% aplica la antirrábica anual a tiempo" en Argentina, atribuido a campañas sin fuente directa, en una nota promocional | secondary | ídem |
| Hay software veterinario con avisos por WhatsApp (VetPaw, Zuvet); no se sabe cuántas clínicas lo usan | secondary | ídem |

Ninguna señal mide exactamente "más de un mes de atraso" ni "no sabe cuándo toca", y casi ninguna es argentina: la encuesta y las entrevistas siguen haciendo falta.

## Outcome de negocio

Usuarios recurrentes: personas que cargan una mascota y vuelven cuando llega un aviso (ver `docs/product/overview.md`). Todavía no hay modelo de ingresos; las alternativas a evaluar son freemium, cobro a la veterinaria o alianzas con pet shops y laboratorios.

## Restricciones

- Producto nuevo, sin usuarios ni datos propios: la primera evidencia tiene que venir de afuera (mercado, encuestas, entrevistas).
- Datos de salud animal y datos personales del dueño: hay que revisar los requisitos de privacidad del país donde se lance.
- Contexto AFPM: el README dice que el brief del producto se entrega en clase. Si ese brief define el segmento o el outcome de otra manera, este documento se revisa.

## Creencias

Están registradas en `docs/product/overview.md`, que es el registro único.

- [opportunity: olvido-de-cuidados-preventivos] [value] Al menos 1 de cada 3 dueños de perro o gato tuvo, en los últimos 12 meses, una vacuna o un antiparasitario atrasado más de un mes, o no sabe cuándo le toca el próximo.
- [opportunity: olvido-de-cuidados-preventivos] [value] Los dueños a los que les pasa le dan importancia. Se confirma si al menos la mitad de los entrevistados con atraso cuenta una consecuencia concreta o cambió algo después.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño (B2C): al menos 1 de cada 10 dueños que usan el producto de forma recurrente paga un plan mensual equivalente a USD 2 o más (precio de referencia provisorio).
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria (B2B): al menos 1 de cada 5 clínicas contactadas acepta pagar un abono mensual equivalente a USD 20 o más (ticket provisorio) por recuperar las consultas que pierde, y la decisión la firma el dueño o administrador de la clínica.

## Agenda de investigación

| Creencia | Instrumento | Decisión que habilita | Para cuándo |
|---|---|---|---|
| [value] Los atrasos son frecuentes | 1. Investigación secundaria (`/research-market`): datos de cobertura de vacunación y de cumplimiento de la desparasitación, y reseñas de apps existentes | Saber si vale la pena encuestar o si hay que reformular el problema | Hecho el 2026-12-05: apoya la frecuencia, sin datos argentinos |
| [value] Los atrasos son frecuentes | 2. Encuesta (`/design-survey`) a dueños de perros y gatos, con opt-in para entrevista | Elegir el sub-segmento donde el problema es más intenso | 2026-12-18 |
| [value] Causa del atraso (olvido, no conocer el calendario, plata o no ver la necesidad); sin creencia registrada, condiciona si un aviso resuelve | Entrevistas (`evidence/interview-guides/2026-12-09-1109-olvido-de-cuidados-preventivos.md`, meta 3) | Saber si un recordatorio ataca la causa principal o hay que reformular | 2026-12-23 |
| [value] Al dueño le importa | 3. Entrevistas (`/design-interview`) a quienes dieron opt-in, priorizando a los "resueltos" y a los que tuvieron atrasos | Saber qué usan hoy y contra qué compite la app; insumo para `/explore-solutions` | 2026-12-23 |
| [viability] Pagador dueño (B2C) | Precios y planes pagos de apps parecidas (secundaria) para fijar el precio de referencia. Después, conversión a pago en una prueba sin producto ("fake door") con dueños que usan el prototipo | Decidir si vale la pena un modelo freemium para dueños | 2026-12-23 (precios) |
| [viability] Pagador veterinaria (B2B) | Conversaciones con clínicas (`evidence/interview-guides/2026-12-09-1151-conversaciones-con-clinicas.md`). La aceptación de un precio concreto se prueba después, con una conversación de compra: cuántos clientes no vuelven, cuánto les cuesta, qué hacen hoy para recuperarlos, qué rango de abono mensual aceptarían y quién firma la decisión | Decidir si el negocio es B2C, B2B o ambos | 2026-12-23 |

El uso recurrente a 90 días pasó a ser una creencia `[product]` el 2026-12-09 (al menos 30%, se prueba en el prototipo).

## Ideas candidatas (sin evaluar)

Son soluciones que aparecieron al plantear la oportunidad. Quedan anotadas y van a competir en `/explore-solutions`; ninguna está aprobada.

- App con la ficha de salud de la mascota y notificaciones de vencimiento (la idea original de PetCare AI).
- Cargar la libreta sanitaria sacándole una foto: la AI lee las vacunas y las fechas y arma el calendario sola (posible lugar real para la "AI"). Compartida con historial-no-disponible.
- Recordatorios por WhatsApp, sin instalar ninguna app.
- Herramienta para que la veterinaria mande recordatorios a sus clientes.
- Calendario compartido de la mascota entre los miembros de la familia.

### Preguntas de solución para cuando se exploren alternativas

Estas dudas dependen de qué solución se elija. Se van a registrar como creencias `[feature: {slug}] [usability]` o `[feasibility]` de la alternativa que corresponda, no a nivel producto.

- [usability] Cargar el historial inicial es la barrera principal: si cargar una mascota con su historial lleva más de 5 minutos, menos de la mitad de quienes empiezan lo termina. (Aplica a cualquier alternativa con carga manual.)
- [usability] Los usuarios aceptan y responden los avisos: al menos el 70% da permiso de notificaciones y al menos el 50% de los avisos de vencimiento termina en una acción (marcar como hecho, pedir turno, posponer). (Aplica a la app con notificaciones; para WhatsApp cambia la pregunta.) Prueba: medir las notificaciones en un prototipo; refuta si menos del 50% de los vencimientos termina en una acción.
- [feasibility] Una AI puede leer una foto de la libreta sanitaria: extrae la vacuna o el antiparasitario y la fecha con al menos 90% de acierto en una muestra de 30 libretas reales. (Aplica solo a la carga desde una foto.) Prueba: benchmark a ciegas con 30 libretas reales variadas (distintas veterinarias, letra a mano, stickers de vacuna); refuta si el acierto en vacuna y fecha es menor al 90%.
