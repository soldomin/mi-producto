---
created: 2026-12-17 10:42
spec: docs/product/features/recordatorios-whatsapp/spec.md
exposure-plan: none
level: feature completa — versión wizard-of-oz del spec (alta por chat, envío semiautomático, 30+ dueños, 3 meses)
status: designed
---

# Métricas: Recordatorios de vacunas y antiparasitarios por WhatsApp

## Audiencia objetivo
Dueños de perro o gato propio en Argentina a los que hoy no les avisa nadie (ni la veterinaria ni una alarma o calendario propios), reclutados para el wizard-of-oz, que aceptaron participar y recibieron el número. Son los casos de Camila Ferreyra y Héctor Giménez. Martín Rossi (persona negativa) queda afuera. Fuente: segmento del spec y del overview; no hay plan de exposición. Tamaño: 30 o más (spec, `solution-tests.md`). Se cuenta por dueño, no por mascota; no es colaborativa.

Lecturas aparte, solo de dirección y sin cambiar el denominador: 1 mascota contra 2 o más, y quienes ya tienen aviso (de la veterinaria o propio, D2 del ensayo de T1) si se cuelan en el reclutamiento.

## Frecuencia esperada
Un recordatorio por mes y por mascota con pipeta o comprimido mensual, cada 3 meses con antiparasitario interno o comprimido trimestral, una vez por año con vacunas. Fuente: `opportunities/olvido-de-cuidados-preventivos/materials/t1-recordatorios-whatsapp/03-tabla-frecuencias.md` (borrador sin firma veterinaria) y la recomendación de 12 meses de protección en `evidence/research/2026-12-05-0938-olvido-de-cuidados-preventivos.md` (`secondary`). Qué parte de los dueños usa un producto mensual: `assumption`.

Ventana de retención: 90 días desde el cierre del alta, leída por recordatorio (el 2.º y el 3.º de cada dueño). Quien en 90 días tiene programados menos de 3 recordatorios (solo cuidados trimestrales o anuales) sigue en el denominador, y su n se informa aparte.

## Acquisition
- **Signal:** termina el alta con al menos un cuidado con aviso programado.
- **Expanded definition:** dueño de la audiencia que aceptó el consentimiento con un SÍ explícito, cargó al menos una mascota y recibió el mensaje de cierre del alta con al menos un cuidado con aviso. Un alta que termina con todos los cuidados en `sin_fecha_base` o `no_aplica_vet` no cuenta.
- **Calculation:** dueños con alta completa / audiencia, dentro de los 14 días desde que recibieron el número. Aparte: alta completa / alta iniciada (cláusula 3 de la hipótesis) y la mediana de `minutos_alta` (creencia `[usability]`).
- **Target:** 50% o más · **Why:** es el piso de la cláusula 3 ("menos de la mitad de quienes empiezan el alta la terminan"). Medida sobre la audiencia es un poco más exigente, porque también cuenta a quien nunca escribió.
- **Events needed:** `numero_entregado` (dueno_id, origen, aviso_previo: ninguno | veterinaria | propio, fecha) · `consentimiento_aceptado` (dueno_id, fecha) · `alta_iniciada` (dueno_id, fecha) · `alta_completada` (dueno_id, n_mascotas, cuidados_con_aviso, cuidados_sin_recordatorio, minutos_alta, fecha) · `baja` (dueno_id, momento: alta | recordatorio | otro, fecha)

## Activation
- **Signal:** el dueño declara una acción por su primer recordatorio dentro de los 7 días posteriores al envío, sin haber recibido un segundo aviso.
- **Expanded definition:** dueño que cuenta para acquisition. Primer recordatorio = el primero que se le manda, de cualquier mascota y cualquier cuidado. Si por error del operador salió un segundo aviso por el mismo vencimiento, ese recordatorio no vale y se informa como incidente.
- **Signal threshold:** `codigo_respuesta` en `hecho`, `turno_o_compra` o `pospone_con_fecha` · **Why:** es la misma línea que la creencia `[value]` del 50% y la cláusula 1 de la hipótesis, y deja comparables a T1 y al wizard-of-oz. El valor del spec es enterarse a tiempo y actuar, no recibir el mensaje · **Excludes:** `pospone_sin_fecha`, `otra`, `sin_respuesta`; cualquier respuesta al mensaje del día 8 (aunque diga que lo hizo); consultas de salud; que lo haya leído.
- **Calculation:** dueños activados / audiencia. Aparte: activados / acquisition; tasa por recordatorio sobre todos los recordatorios enviados (cláusula 1, literal); y activación sin los dueños que respondan `ya_aviso_vete` o `ya_tiene_aviso_propio` (D2). Si T1 deja la verificación por debajo del 70%, se verifica en toda la muestra (`solution-tests.md`).
- **Target:** 25% o más de la audiencia · **Why:** la meta de acquisition (50%) por el piso de la creencia `[value]` (50% de quienes reciben el aviso). Como conversión: 50% o más de quienes completaron el alta.
- **Events needed:** `recordatorio_enviado` (dueno_id, mascota, cuidado, n_recordatorio_dueno, fecha_vencimiento, fecha_envio_real) · `respuesta_recordatorio` (dueno_id, n_recordatorio_dueno, codigo_respuesta, cuenta_como_accion, fecha_respuesta, dias_desde_envio, formato: texto | audio, fecha_pospuesta) · `segundo_aviso_enviado` (control, debería quedar en 0) · `pregunta_dia8_enviada` · `respuesta_dia8` (causa: olvido | plata | no_ve_necesidad | ya_aviso_vete | ya_tiene_aviso_propio | no_sabe_si_la_tiene | otra | sin_dato) · `accion_verificada` (sí | no | sin verificar)

## Retention
- **Signal:** acción declarada (mismo umbral que activation) en el 2.º y en el 3.º recordatorio del dueño, sin baja antes del día 90.
- **Expanded definition:** dueño que cuenta para acquisition. Los recordatorios se numeran por dueño, sin importar la mascota ni el cuidado. Los dos tienen que terminar en acción, porque el outcome es que el aviso se vuelva costumbre.
- **Retention curve:** cohorte = semana de cierre del alta. Por cohorte, el porcentaje de la audiencia que actúa en el recordatorio 1, 2 y 3, y la curva por días hasta el 90. Con 30 dueños y pocas cohortes, la lectura es direccional y se informa con su n.
- **Calculation:** dueños retenidos / audiencia, a los 90 días del cierre del alta. Aparte: retenidos / acquisition (creencia `[product]`), retenidos / activados, y la tasa por recordatorio del 2.º y el 3.º entre los activados (cláusula 2, literal).
- **Target:** 15% o más de la audiencia · **Why:** es el 30% de quienes completaron el alta, la creencia `[product]` de uso recurrente a 90 días (indicador temprano del outcome). Es más exigente que la cadena de pisos de la feature (50% × 50% = 25% de quienes completaron el alta). Se decidió mantener el 30% del outcome y dejar asentado que cumplir los pisos de la feature no alcanza para él.
- **Events needed:** los de activation (`recordatorio_enviado` con n_recordatorio_dueno, `respuesta_recordatorio`) y `baja`.

## Satisfaction
- **Instrument:** CSAT de una pregunta por WhatsApp · **Question:** "Del 1 al 5, ¿qué tan conforme estás con los avisos que te mandamos?" · **When it shows:** en el mensaje de cierre del día 90 del wizard-of-oz, antes de cualquier mensaje de precio (T2a), para no contaminar la respuesta y no sumar mensajes durante el período de silencio del recorrido · **Cut:** 4 o 5.
- **Expanded definition:** se manda a los dueños que cuentan para acquisition y no pidieron la baja. Quien pidió la baja no recibe más mensajes y cuenta como no satisfecho en el valor sobre la audiencia.
- **Calculation:** dueños con 4 o 5 / audiencia. Aparte: la tasa de respuesta y la proporción con 4 o 5 entre quienes respondieron.
- **Target:** 25% o más de la audiencia · **Why:** el 50% de quienes completaron el alta. Es `assumption`: no hay benchmark para este número.
- **Events needed:** `csat_enviada` (dueno_id, fecha) · `csat_respondida` (dueno_id, puntaje, texto_libre, fecha)

## Business metrics
No hay sponsor interno. Las métricas de viabilidad declaradas en el overview, tal como están:
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador dueño: al menos 1 de cada 10 dueños que usan el producto de forma recurrente paga un plan mensual de USD 2 o más. Prueba: T2a.
- [opportunity: olvido-de-cuidados-preventivos] [viability] Pagador veterinaria: al menos 1 de cada 5 clínicas contactadas acepta un abono de USD 20 o más por mes, y lo decide el dueño o administrador. Prueba: T2b.
- [product] [viability] Al menos 3 de cada 10 veterinarias contactadas aceptan recomendar la app a sus clientes.
- [feature: recordatorios-whatsapp] [feasibility] El costo de mensajería de la API de WhatsApp Business por mascota y por año entra en el precio que pague quien termine pagando. Prueba: T3 (no más del 10% del ingreso).

Las unit economics quedan pendientes hasta tener un precio de referencia. Ninguna se lee con los datos de uso de esta feature.

## Exposure plan reconciliation
No hay plan de exposición (`exposure-plan: none`).

**Referencia para leer las cuatro métricas: la cohorte de reclutamiento del wizard-of-oz** (devolución docente, 2026-12-17). Sin niveles, no hay una audiencia por nivel contra la que comparar, así que el denominador y las metas de acquisition, activation, retention y satisfaction son siempre los dueños reclutados que recibieron el número (sección Audiencia objetivo). Consecuencias:
- Un resultado vale para esa cohorte (sin aviso de nadie, reclutada para el piloto) y no se extrapola a otra audiencia, por ejemplo a quienes ya usan una app de registro, que es el público de las reseñas de `evidence/insights/2026-12-17-1030-feedback-apps-salud-mascotas.md`.
- Si cambia el reclutamiento (otro canal, se cuelan dueños con aviso), se informa como cohorte aparte y no se suma al denominador.
- Cuando exista el plan de exposición, el denominador pasa a ser la audiencia de cada nivel y esta conciliación se rehace por nivel.

Mientras tanto, se concilia con las cláusulas de refutación de la hipótesis del spec y con las creencias del overview:
- Cláusula 1 (menos del 50% de los recordatorios terminan en acción) → activation, lectura aparte de la tasa por recordatorio sobre todos los recordatorios enviados. La meta de activation (50% de acquisition) es el mismo piso.
- Cláusula 2 (entre los activados, menos del 50% del 2.º y el 3.º terminan en acción) → retention, lectura aparte de la tasa por recordatorio entre activados. La meta de retention es más exigente que esta cláusula (ver Why).
- Cláusula 3 (menos de la mitad de quienes empiezan el alta la terminan) → acquisition, conversión alta iniciada → alta completa.
- [product] [value] 30% a 90 días → retention, retenidos / acquisition.
- [feature] [usability] alta en menos de 5 minutos → no la lee ninguna métrica AARS. Se informa con `minutos_alta`.
- [feature] [feasibility] sin errores de fecha en los primeros 50 recordatorios → no la lee ninguna métrica AARS. Es una revisión del operador al inicio del wizard-of-oz.
