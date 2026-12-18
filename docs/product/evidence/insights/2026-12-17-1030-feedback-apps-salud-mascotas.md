---
created: 2026-12-17 10:30
source: real
corpus: docs/product/evidence/data/2026-12-17-1008-reviews-apps-salud-mascotas.md
metrics-analysis: none
period: 2018-06-21 to 2026-11-21
---

# Análisis de feedback: apps de registro y recordatorios de salud de mascotas (alternativa actual)

Conteo: [2026-12-17-1030-feedback-apps-salud-mascotas.py](2026-12-17-1030-feedback-apps-salud-mascotas.py)

## Corpus

**Entradas:**
- 40 entradas `real`, de tres fuentes:
  - **S1 · 11pets** (App Store EE. UU.): 10
  - **S2 · GreatPetCare** (App Store EE. UU.): 10
  - **S3 · DogCat** (Google Play Argentina, orden "más relevantes"): 20
- **Dentro del alcance:** 32 (S1 10, S2 9, S3 13).
- **Fuera del alcance:** 8. Son seguimiento de peso, altura, síntomas o nutrición, actividades diarias, y elogios genéricos (R12, R22, R26, R27, R28, R33, R39, R40).
- **Tipos, entre las 32:** 11 `bug`, 9 `praise`, 6 `usability`, 3 `request`, 3 `complaint`.
- **Conteo:** una entrada con dos partes cuenta en los dos temas, así que los porcentajes suman más de 100%.

**Sesgos:**
- Las tres fuentes son de gente que ya usa una app de registro. Está más cerca de la persona negativa (Martín) que del segmento.
- S1 pesa con el enojo por la migración de 2023.
- S3 es la mitad del corpus y el orden de Play favorece a las reseñas positivas.
- Quien abandonó en silencio no aparece.

**Paráfrasis:** el corpus guarda paráfrasis. Cada tema cita los ids; el texto literal está en la URL de cada fuente.

**Tendencia:** `n/a` en todos los temas. Son tres apps con períodos distintos y una de ellas viene ordenada por relevancia, así que las fechas no forman una serie comparable.

**Criterios de etiquetado** (aceptados el 2026-12-17):
- **Partes:** `recordatorios`, `carga`, `historial`, `estabilidad`, `precio`, `soporte`, `varias-mascotas`, `navegación`.
- **Fuera de alcance:** seguimiento de peso, altura, síntomas, nutrición, paseos y comidas, y elogios genéricos.
- **Medicación:** queda dentro de `recordatorios`.

## Temas

### F1. Recordatorios que no avisan, avisan mal o no se pueden cerrar
- **Entradas:** 8 (25%).
- **Fuentes:** S1 1, S2 4, S3 3.
- **Parte:** `recordatorios`.
- **Tipo:** `bug` (3), `request` (3), `complaint` (1), `usability` (1).
- **Severidad:** alta. Es la función central y falla de tres formas:
  - **No llega o no se ve:** R14, R15, R23, y R09, que borra las notificaciones y el aviso se le pierde.
  - **Avisa algo que no corresponde:** una vacuna que el veterinario dio por no necesaria (R11), o una vacuna combinada que la app cuenta como atrasada (R18).
  - **No se puede confirmar que se hizo:** la app pasa sola a la próxima fecha (R14).
- **Tendencia:** n/a.
- **Citas:** R14, R23 (ver fuente).

### F2. Actualizaciones que rompen la app y pierden datos
- **Entradas:** 8 (25%).
- **Fuentes:** S1 5, S2 2, S3 1.
- **Parte:** `estabilidad`.
- **Tipo:** `bug` (7), `complaint` (1).
- **Severidad:** alta. Es la causa de abandono más citada. Cuatro entradas cuentan que se van o abandonan años de datos (R03, R06, R29, y R19 por un motivo cercano). Los datos quedan atados a la app y se pierden con ella.
- **Peso de S1:** está concentrado en 11pets, en 2023.
- **Tendencia:** n/a.
- **Citas:** R02, R06 (ver fuente).

### F3. Cargar las fechas y las recurrencias a mano cuesta o no se puede
- **Entradas:** 6 (19%).
- **Fuentes:** S2 4, S3 2.
- **Parte:** `carga`.
- **Tipo:** `usability` (4), `complaint` (1), `request` (1).
- **Severidad:** media-alta. Corta el alta (R19), impide cargar lo que el dueño tiene en papel (R20) y obliga a reprogramar a mano cada antiparasitario (R36, R38).
- **Tendencia:** n/a.
- **Citas:** R36, R20 (ver fuente).

### F4. Precio y muros de pago
- **Entradas:** 6 (19%).
- **Fuentes:** S1 2, S2 2, S3 2.
- **Parte:** `precio`.
- **Tipo:** mixto (`bug`, `complaint`, `usability`, 2 de cada uno).
- **Severidad:** media. Aparece sobre todo junto con otro problema: el cobro llega después de que la app se rompió (R03, R10) o en medio de la carga (R19).
- **Preferencia:** la suscripción se percibe cara y dos entradas prefieren un pago único (R29, R38).
- **Tendencia:** n/a.
- **Citas:** R19, R38 (ver fuente).

### F5. Tener el historial a mano para el veterinario
- **Entradas:** 6 (19%).
- **Fuentes:** S1 4, S2 1, S3 1.
- **Parte:** `historial`.
- **Tipo:** mayoría `praise`, más un `bug` de carga de archivos (R04) y la pérdida de los informes (R06).
- **Severidad:** no aplica en general, porque es lo que más se valora. Donde falla, el dueño lo vive como pérdida.
- **Tendencia:** n/a.
- **Citas:** R07, R13 (ver fuente).

### F6. Recordatorios valorados
- **Entradas:** 4 (12%).
- **Fuentes:** S1 1, S3 3.
- **Parte:** `recordatorios`.
- **Tipo:** `praise`.
- **Qué se valora:**
  - que marque lo atrasado (R05);
  - que avise de forma periódica (R35);
  - que avise la medicación a quien "se olvida de todo" (R37).
- **Tendencia:** n/a.
- **Citas:** R35, R37 (ver fuente).

### F7. Varias mascotas y varios cuidadores
- **Entradas:** 3 (9%).
- **Fuentes:** S3 3.
- **Parte:** `varias-mascotas`.
- **Tipo:** `praise`.
- **Qué se valora:** que no limite la cantidad de mascotas y que se pueda compartir con otros cuidadores (R24, R32, R34).
- **Tendencia:** n/a.

### F8. Navegación
- **Entradas:** 3 (9%).
- **Fuentes:** S1 1, S3 2.
- **Parte:** `navegación`.
- **Tipo:** `usability` (2), `bug` (1).
- **Severidad:** baja. La app es lenta, confusa al principio o tiene errores en el primer uso (R01, R21, R31).
- **Tendencia:** n/a.

### F9. Soporte
- **Entradas:** 3 (9%).
- **Fuentes:** S1 2, S2 1.
- **Parte:** `soporte`.
- **Tipo:** mixto. Una entrada cuenta que soporte lo arregló (R08) y dos que no respondió (R02, R17).
- **Severidad:** baja por sí solo. Agrava F2.
- **Tendencia:** n/a.

## Contra las hipótesis de métricas

No aplica. No hay análisis de métricas: la feature todavía no existe.

## Señales débiles (una sola mención)

- **R16:** la cuenta y el inicio de sesión bloquearon el primer uso.
- **R17:** al cambiar de teléfono perdió la suscripción que había pagado.
- **R13:** el historial cargado en la sala de espera sirvió en una emergencia. Toca a `historial-no-disponible`.
- **R30:** pide "alarmas reales" como las de las apps de ciclo menstrual: un recordatorio que interrumpa, no un registro.

## Lectura para `recordatorios-whatsapp` (interpretación, no evidencia del segmento)

- **F1 y F3 son los dos riesgos que el spec ya atiende:**
  - El aviso por WhatsApp no depende de una notificación que se borra (R09).
  - Las respuestas 1/2/3 permiten marcar lo hecho (R14).
  - `no_aplica_vet` cubre R11 y R18.
  - La reprogramación automática después de una respuesta 1 o 2 resuelve R36 y R38.
- **F2 es una ventaja posible del chat:** no hay app que actualizar ni datos atados a un teléfono. Ojo: el spec dice que los datos se borran a 30 días de la baja, así que el dueño tampoco "se lleva" un historial.
- **Lo que este corpus no puede decir:** si alguien sin aviso de nadie (Camila, Héctor) actúa cuando le llega el recordatorio. Eso sigue en T1.

**Creencias del overview:** no se anota ninguna. El feedback es sobre otra solución (apps) y de otra audiencia (gente que ya usa una app), así que no confirma ni debilita ninguna creencia `[feature: recordatorios-whatsapp]`.

## Decisiones sobre las propuestas del análisis

**Criterio de producto** (definido por la PM el 2026-12-17, a partir de la devolución docente): se acepta lo que cambia una decisión de la cohorte del piloto (spec, T1, T2a o wizard-of-oz). Lo que viene solo de quienes ya usan una app queda como señal hasta que lo confirme alguien del segmento.

Todo este corpus viene de quienes ya usan una app, así que ninguna propuesta cambia por ahora el spec ni las pruebas. Lo que se aceptó es el método del análisis, no decisiones del piloto.

| Propuesta | Estado | Cómo la decide el criterio |
|---|---|---|
| Partes de etiquetado y fuera de alcance (peso, altura, síntomas, nutrición, paseos, elogios genéricos) | Aceptada | Deja dentro solo lo que toca una decisión del piloto: el spec no tiene seguimiento de peso ni de nutrición. Es método, no cambia el piloto. |
| Medicación dentro de `recordatorios` | Aceptada | Para el piloto es el mismo flujo de aviso y respuesta. Es método, no cambia el piloto. |
| No anotar creencias del overview | Aceptada | Es otra solución y otra audiencia: no confirma ni debilita una creencia de la cohorte. |
| F2: el spec borra los datos a 30 días de la baja, así que el dueño no se lleva un historial | Señal | Viene solo de usuarios de apps. Se revisa el spec si dueños del piloto piden sus datos o su historial al darse de baja. |
| F4: preferencia por un pago único en vez de suscripción (R29, R38) | Señal | Viene solo de usuarios de apps. T2a sigue como está. Se revisa si en T2a algún participante rechaza la suscripción y pide pagar una vez. |
| F7: compartir con otros cuidadores | Señal | Viene solo de usuarios de apps. El spec ya trata "Varias mascotas" como ampliación de alcance. Se revisa si en el wizard-of-oz aparecen pedidos para sumar a otro cuidador. |
| R30: un aviso que interrumpa ("alarmas reales") | Señal | Una sola mención, de usuarios de apps. No cambia el formato del aviso. |
| R13: historial a mano en una emergencia | Señal para `historial-no-disponible` | No toca una decisión de este piloto. Queda como señal de la otra oportunidad. |
