---
created: 2026-12-09 11:48
status: framed
segment: Dueños de perros y gatos que necesitan mostrar o consultar el historial de salud de su mascota fuera de su veterinaria habitual (guardia, cambio de veterinaria, guardería u hotel, viaje, adopción o tránsito)
personas: hector-gimenez, lucia-benitez, camila-ferreyra, martin-rossi, dra-veronica-sosa
---

# Oportunidad: el historial de salud de la mascota no está a mano cuando hace falta

Cuando una mascota sale de su veterinaria habitual (una guardia de noche, un cambio de veterinario, una guardería que pide el carnet, un viaje, una adopción), el dueño tiene que mostrar o recordar vacunas, medicación, análisis y enfermedades. Esa información está repartida entre la libreta en papel, cuadernos, la memoria del dueño y la ficha de la clínica, y en el momento en que se necesita no suele estar a mano o no se entiende. Se separó de [olvido-de-cuidados-preventivos](../olvido-de-cuidados-preventivos/brief.md) el 2026-12-09 porque es otro problema: allá se trata de aplicar algo a tiempo, acá de tener la información cuando alguien la pide.

## Segmento y personas

- **Héctor Giménez** (primary): lo sufre, y es su caso más grave. En una guardia de noche se olvidó el cuaderno y tuvo que explicar de memoria la medicación de una gata con insuficiencia renal.
- **Lucía Benítez** (secondary): lo sufre. Cuando un animal se adopta, la información se pierde: la familia no sabe qué le falta y le escribe meses después.
- **Camila Ferreyra** (primary): lo sufre. No entiende la libreta que le dio el refugio (stickers y letra a mano) y en enero una guardería le va a pedir el carnet al día.
- **Martín Rossi** (negative): no lo sufre. Va siempre a la misma veterinaria, que tiene todo. Marca el límite: quien nunca sale de su veterinaria no tiene este problema.
- **Dra. Verónica Sosa** (tertiary): no lo sufre como dueña, pero completa a mano las libretas y recibe pacientes sin historial. Informa la viabilidad (quién carga los datos y quién paga), no el valor.
- Falta: un dueño que viaja o deja la mascota en guarderías con frecuencia. Es donde la necesidad se repetiría más seguido, y ninguna persona lo representa.

## Señales

| Señal | Procedencia | Fuente |
|---|---|---|
| Hay datos de salud (enfermedades existentes, entre otros) que el dueño quiere tener a mano | unverified | Idea original del producto (conversación del 2026-12-04) |
| "6 de cada 10 tutores pierden o no llevan la libreta", de encuestas en clínicas sin muestra ni fuente, en una nota promocional | secondary | `evidence/research/2026-12-05-0938-olvido-de-cuidados-preventivos.md` |
| Una tesis de UdeSA: los dueños coordinan por WhatsApp o teléfono y querrían un historial centralizado (solo el resumen) | secondary | ídem |
| La antirrábica es obligatoria y anual; para viajar dentro del país se pide el certificado, y para el exterior el CVI de SENASA | secondary | ídem |
| CABA tramita una Libreta Sanitaria Digital oficial cargada por veterinarios, que exigiría registros a guarderías y hoteles (proyecto de oct-2026, sin aprobar) | secondary | ídem |
| La queja principal en las reseñas de apps de registro es lo tedioso de cargar los datos | secondary | ídem |
| Que las guarderías pidan hoy la libreta | unverified | Conocimiento del modelo en el research; falta verificar |

## Outcome de negocio

Usuarios recurrentes: personas que cargan una mascota y vuelven a usar el producto (ver `docs/product/overview.md`). El riesgo propio de esta oportunidad es la frecuencia: si el historial se necesita pocas veces por año, no sostiene el uso recurrente por sí solo y queda como complemento de olvido-de-cuidados-preventivos.

## Restricciones

- Producto nuevo, sin usuarios ni datos propios.
- Datos de salud animal y datos personales del dueño: la Ley 25.326 aplica a los datos del dueño (consentimiento, inscripción de la base en la AAIP).
- Si se aprueba la Libreta Sanitaria Digital de CABA, aparece un sustituto gratuito y oficial para el registro de vacunas en esa ciudad.

## Creencias

Están registradas en `docs/product/overview.md`, que es el registro único.

- [opportunity: historial-no-disponible] [value] En los últimos 12 meses, al menos 1 de cada 4 dueños de perro o gato necesitó el historial de salud fuera de su veterinaria habitual, no lo tenía a mano, y eso tuvo un costo concreto.
- [opportunity: historial-no-disponible] [value] La libreta sanitaria en papel les falla a los dueños: al menos 6 de cada 10 entrevistados que la usan cuentan un problema concreto con ella. (Era una creencia `[product]`; se movió acá el 2026-12-09.)
- [opportunity: historial-no-disponible] [viability] Los dueños que lo sufren necesitan el historial fuera de su veterinaria al menos 2 veces por año por mascota.

## Agenda de investigación

| Creencia | Instrumento | Decisión que habilita | Para cuándo |
|---|---|---|---|
| [value] Al menos 1 de cada 4 lo vivió con un costo | Encuesta: Q7 sumada el 2026-12-09 a `evidence/surveys/2026-12-09-1104-olvido-de-cuidados-preventivos.md` (resultado direccional) | Saber si la oportunidad es lo bastante grande para seguir trabajándola | 2026-12-17 (primera revisión de la encuesta) |
| [value] La libreta en papel falla | Entrevistas: sumar una meta a la guía actual o hacer una guía propia | Saber qué falla de la libreta (se pierde, no está a mano o no se entiende); cada causa pide una solución distinta | 2026-12-23 |
| [viability] Frecuencia de la necesidad | Entrevistas: contar las situaciones de los últimos 12 meses (guardia, guardería, viaje, cambio de veterinaria) | Decidir si es una oportunidad propia o un complemento de olvido-de-cuidados-preventivos | 2026-12-23 |
| Quién carga los datos y quién paga | Conversaciones con clínicas (`evidence/interview-guides/2026-12-09-1151-conversaciones-con-clinicas.md`, meta 4): si cargarían lo que aplican en un registro que el dueño lleva consigo | Insumo para comparar soluciones | 2026-12-23 |

## Ideas candidatas (sin evaluar)

- Cargar la libreta sacándole una foto: la AI lee las vacunas y las fechas (compartida con olvido-de-cuidados-preventivos).
- Ficha de salud de la mascota en el celular, para mostrar en una guardia o en una guardería (con un QR o un link).
- La veterinaria carga lo que aplica y el dueño lo lleva consigo (el modelo de VetCard).
- Traspaso del historial al adoptante, para hogares de tránsito y refugios.
