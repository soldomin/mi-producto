# PetCare AI — overview
created: 2026-12-04 17:15

## Producto

PetCare AI es una idea propia, todavía sin producto ni usuarios. Es una app para dueños de mascotas que reúne los datos de salud de cada animal (vacunas anuales, antiparasitarios, enfermedades existentes y otros datos que iremos descubriendo) y avisa cuando algo está por vencer.

**Modo:** producto nuevo (sin producto, usuarios ni datos propios) · comercial (tiene que generar ingresos, ya sea de los dueños o de las veterinarias). No hay sponsor interno: la viabilidad se prueba con pagador, canal y unit economics. Las unit economics (costo de conseguir un usuario contra lo que paga) quedan pendientes hasta tener un precio de referencia.

## Outcome

Conseguir usuarios que **sigan usando** la app: personas que cargan al menos una mascota y vuelven a usarla cuando les llega un aviso. Que alguien se registre una vez no cuenta como usuario.

Todavía no hay modelo de negocio definido. Cuando lo haya, este outcome se revisa.

## Creencias (registro único)

Cada creencia se escribe de forma que una prueba pueda refutarla. Sin anotación = no verificada.

En este nivel van solo creencias sobre el usuario y el producto. Las de usabilidad y factibilidad dependen de la solución elegida: se registran como `[feature: {slug}]` cuando se exploren alternativas (ver las preguntas pendientes en el brief de la oportunidad).

### Producto
- [product] [value] Hoy los dueños no tienen un sistema que les avise: menos de la mitad recibe recordatorios de su veterinaria o usa un calendario o alarma para vacunas y antiparasitarios. Si la mayoría ya lo tiene, la app compite contra algo que funciona y no contra la nada. — Prueba: pregunta de comportamiento en la encuesta ("¿cómo te enteraste de la última vacuna?"); refuta si el 50% o más ya tiene un aviso.
- [product] [value] Los dueños quieren registrar más que vacunas y antiparasitarios: al menos el 30% de los usuarios carga en el primer mes otro dato (enfermedad, medicación, alergia, peso).
- [product] [value] La AI es lo que hace elegir PetCare AI frente a una app de recordatorios común: al comparar las dos versiones, al menos 1 de cada 2 dueños elige la versión con AI y la razón que da es una función de AI.
- [product] [value] El producto genera uso recurrente (indicador temprano del outcome): al menos el 30% de quienes cargan una mascota sigue usándolo a los 90 días. — Prueba: retención a 90 días en el prototipo; refuta si queda por debajo del 30%. Umbral fijado por debajo del mejor benchmark de apps de salud (36% a 90 días, Apptentive 2021). Se movió desde [opportunity: olvido-de-cuidados-preventivos] el 2026-12-09, con el umbral bajado del 40% al 30%.
- [product] [viability] Las veterinarias son un canal para conseguir usuarios: al menos 3 de cada 10 veterinarias contactadas aceptan recomendar la app a sus clientes.

### Oportunidad: olvido-de-cuidados-preventivos
- [opportunity: olvido-de-cuidados-preventivos] [value] Al menos 1 de cada 3 dueños de perro o gato tuvo, en los últimos 12 meses, una vacuna o un antiparasitario atrasado más de un mes, o no sabe cuándo le toca el próximo.
- [opportunity: olvido-de-cuidados-preventivos] [value] Los dueños a los que les pasa le dan importancia: lo cuentan como un problema (culpa, riesgo para el animal, un viaje o una guardería que no los aceptó) y no como un detalle sin consecuencias. — Prueba: entrevistas a dueños con atraso (guía `evidence/interview-guides/2026-12-09-1109-olvido-de-cuidados-preventivos.md`); se confirma si al menos la mitad cuenta una consecuencia concreta (para el animal, de plata o de logística) o cambió algo después del episodio; refuta si la mayoría lo cuenta como algo sin importancia y no cambió nada. La culpa sin acción cuenta como señal débil.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño (B2C): al menos 1 de cada 10 dueños que usan el producto de forma recurrente paga un plan mensual equivalente a USD 2 o más (precio de referencia provisorio, se ajusta con el benchmark de precios). — Prueba: conversión a pago en una prueba de pago sin producto ("fake door") con el precio de referencia.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria (B2B): las veterinarias pierden consultas porque los clientes no vuelven a vacunar o desparasitar, y al menos 1 de cada 5 clínicas contactadas acepta pagar un abono mensual equivalente a USD 20 o más (ticket provisorio) por recuperarlas. La decisión la firma el dueño o administrador de la clínica, sin aprobación de nadie más. — Prueba: conversaciones con clínicas; refuta si menos de 1 de cada 5 acepta ese rango, o si quien decide es otra persona (una cadena, un socio, un proveedor).

### Feature: recordatorios-whatsapp
Alternativa elegida para probar en `opportunities/olvido-de-cuidados-preventivos/solutions.md` (2026-12-10). Registradas el 2026-12-10.
- [feature: recordatorios-whatsapp] [value] Al menos el 50% de los recordatorios de vencimiento enviados por WhatsApp termina en una acción declarada (aplicó, sacó turno, compró o pospuso con fecha) dentro de los 7 días. Es la más riesgosa: si el dueño recibe el aviso y no actúa, el atraso no venía del olvido. — Prueba: se diseña en `/design-solution-tests`; refuta si es menos del 50%.
- [feature: recordatorios-whatsapp] [usability] Cargar una mascota por chat (especie, edad y últimas fechas) lleva menos de 5 minutos, y al menos la mitad de quienes empiezan termina la carga. — Refuta si termina menos de la mitad.
- [feature: recordatorios-whatsapp] [feasibility] El costo de enviar los recordatorios por la API de WhatsApp Business, por mascota y por año, entra en el precio que pague quien termine pagando (dueño o clínica). — Prueba: T3 en `opportunities/olvido-de-cuidados-preventivos/solution-tests.md` (prueba técnica a cargo de tecnología, diseñada el 2026-12-14).
- [feature: recordatorios-whatsapp] [value] La acción se sostiene: entre los dueños que actuaron con el primer recordatorio, al menos el 50% de sus segundos y terceros recordatorios termina en una acción declarada dentro de los 7 días. — Prueba: wizard-of-oz (30 dueños o más, 3 meses); refuta si queda por debajo del 50%. Registrada el 2026-12-16 desde `features/recordatorios-whatsapp/spec.md`.
- [feature: recordatorios-whatsapp] [feasibility] El sistema calcula los vencimientos a partir de la tabla de frecuencias firmada y de las respuestas del alta sin errores de fecha: en una revisión manual de los primeros 50 recordatorios programados, ninguno tiene una fecha que contradiga la tabla o la libreta. — Prueba: revisión del operador al inicio del wizard-of-oz; refuta con un solo error de fecha. Registrada el 2026-12-16 desde `features/recordatorios-whatsapp/spec.md`.

### Oportunidad: historial-no-disponible
- [opportunity: historial-no-disponible] [value] En los últimos 12 meses, al menos 1 de cada 4 dueños de perro o gato necesitó el historial de salud de su mascota fuera de su veterinaria habitual (guardia, cambio de veterinaria, guardería, viaje, adopción) y no lo tenía a mano, y eso tuvo un costo (repetir una vacuna o un análisis, no lo aceptaron, explicó la medicación de memoria). — Prueba: pregunta de comportamiento en una encuesta y entrevistas; refuta si menos del 25% lo vivió con un costo concreto.
- [opportunity: historial-no-disponible] [value] La libreta sanitaria en papel les falla a los dueños: al menos 6 de cada 10 entrevistados que la usan cuentan un problema concreto con ella (la perdieron, no la tenían encima cuando la necesitaron, no entienden lo que anotó la veterinaria). — Prueba: 10 a 12 entrevistas a dueños que usan libreta; refuta si menos del 60% cuenta un problema concreto.
- [opportunity: historial-no-disponible] [viability] La necesidad es lo bastante frecuente para sostener el uso recurrente (outcome): los dueños que la sufren necesitan el historial fuera de su veterinaria al menos 2 veces por año por mascota. — Prueba: entrevistas (contar las situaciones de los últimos 12 meses); refuta si la mediana es menor a 2 por año. En ese caso el historial no sostiene el outcome por sí solo y queda como complemento de olvido-de-cuidados-preventivos.
