---
created: 2026-12-09 11:04
status: ready-for-pilot
opportunity: olvido-de-cuidados-preventivos
---

# Encuesta: atrasos en vacunas y antiparasitarios de perros y gatos

- **Metas de aprendizaje:**
  - **A. Frecuencia del atraso.** ¿Qué proporción de dueños tuvo en los últimos 12 meses una vacuna o un antiparasitario atrasado más de un mes, o no sabe cuándo le toca el próximo? Creencia: al menos 1 de cada 3. **Decisión:** si se confirma, la oportunidad sigue; si queda por debajo, se reformula el problema antes de entrevistar.
  - **B. Aviso que ya tienen.** ¿Qué proporción ya tiene un sistema que le avisa (la veterinaria, un calendario o una alarma propios)? Creencia: menos de la mitad. Se refuta si es el 50% o más. **Decisión:** contra qué compite la app (contra la nada o contra un aviso que ya funciona) y a quiénes priorizar en las entrevistas.
  - **C. Historial no disponible** (oportunidad `historial-no-disponible`, sumada el 2026-12-09). ¿Qué proporción necesitó el historial fuera de su veterinaria y no lo tenía a mano? Creencia: al menos 1 de cada 4. **Decisión:** si la oportunidad es lo bastante grande para seguir trabajándola.
- **Respondentes objetivo:** personas que viven en Argentina, tienen hoy al menos un perro o un gato a su cargo y se ocupan (solas o compartido) de sus vacunas y antiparasitarios. Quienes cuidan animales en tránsito o en un refugio responden igual, pero quedan marcadas (S3) y se analizan aparte: el número principal se calcula solo con mascotas propias.
- **Duración estimada:** 14 preguntas (3 de screening, 8 sustantivas, una de ellas condicional, 1 abierta, 2 demográficas) más el bloque de opt-in, unos 4 minutos y medio.
- **Antes de lanzar:** prueba corta con 3 a 5 personas (pedido de la docente) para ver si se entienden "más de un mes después" y la diferencia entre vacuna y antiparasitario. Ajustar la redacción y recién después publicar.

### Decisiones de diseño frente al borrador de la IA

- **Se sacó la meta "causa del atraso"** (2026-12-09). Es un "por qué": la encuesta no distingue "me olvidé" de "no sabía cada cuánto iba". Pasó a las entrevistas, y el pretest de la guía confirmó una causa que no estaba prevista ("no conocía el calendario").
- **No se eligió la meta de sub-segmento.** Se cortaron las preguntas de antigüedad de la mascota y de enfermedad crónica, que además dejaban la encuesta en más de 12 preguntas.
- **Q6 dividida en Q6a y Q6b** (2026-12-09, a partir de la devolución docente). La versión de la IA mostraba "de una app" entre las opciones y podía sugerir la solución. Ahora primero se pregunta si llega un aviso y, solo si llega, de dónde viene.
- **Se sumó Q7 (historial)** para medir la creencia de valor de `historial-no-disponible` sin otra encuesta.
- **No se suma un canal ajeno antes de publicar** (2026-12-09). La devolución docente pidió al menos uno para cubrir los huecos de la muestra; se decidió sostener la regla de las 20 respuestas al 17/12 y declarar el sesgo. Si se suma, cada hueco tiene su canal previsto (ver Distribución).

### Cómo se calcula cada creencia

- **A (frecuencia):** cuenta como "con atraso o sin saber" quien responde "Sí" en Q2 (vacuna o antiparasitario) **o** "No sé cuándo le toca" en Q3 (vacuna o antiparasitario). Denominador: respondentes con mascotas propias (S3) que no marcaron "No le toca / no aplica" en ambas filas. Confirma con un 33% o más.
- **B (aviso):** cuenta como "ya tiene aviso" quien en Q4 (la última vacuna) eligió "Me avisó la veterinaria" o "Tenía una alarma o un evento en el calendario". Refuta con un 50% o más. Q5 y Q6a/Q6b sirven para controlar lo mismo con el antiparasitario y con el presente.
- **Cortes previstos para A (feedback docente, 2026-12-09):** además del total, leer la frecuencia del atraso por cantidad de mascotas (Q1: 1 vs. 2 o más), por zona (D1: AMBA vs. interior) y por edad (D2: menos de 35, 35 a 54, 55 o más). Una diferencia grande entre cortes puede marcar un sub-segmento con una oportunidad distinta (por ejemplo, varias mascotas). Con este n los cortes son direccionales: si uno tiene menos de 10 respuestas, se reporta como "sin muestra" y no se interpreta.
- **C (historial):** cuenta quien en Q7 eligió "Sí, y no la tenía o no se entendía". Denominador: respondentes con mascotas propias (S3). Confirma con un 25% o más. La respuesta abierta de Q7 dice si hubo un costo concreto (la creencia lo exige): sin costo, cuenta como señal débil. Este n no alcanza para una conclusión firme sobre historial: es direccional y prepara las entrevistas.

## Screening

Texto de apertura para el respondente: *"Es una encuesta de unos 4 minutos sobre cómo llevás las vacunas y antiparasitarios de tus mascotas. No hay respuestas correctas: nos interesa cómo pasa en la realidad. Las respuestas se usan de forma agregada y anónima."*

S1. ¿Tenés hoy algún perro o gato a tu cargo? [opción múltiple]
   - Sí, perro/s
   - Sí, gato/s
   - No → fin de la encuesta
   > Meta: screening (segmento) y corte por especie

S2. ¿Quién se ocupa de las vacunas y los antiparasitarios (pipetas, pastillas, collares)? [opción única]
   - Yo, principalmente
   - Lo comparto con otra persona de la casa
   - Se ocupa otra persona → fin de la encuesta
   > Meta: screening (que responda quien se ocupa)

S3. Los animales que tenés a tu cargo, ¿son tuyos o están de paso? [opción única]
   - Son míos
   - Están en tránsito o son de un refugio o rescate
   - Las dos cosas
   > Meta: screening. Marca a quienes tienen animales en tránsito para analizarlos aparte; no descalifica.

## Preguntas

Desde acá, si tenés más de un animal, respondé pensando en **cualquiera de tus mascotas**.

Q1. ¿Cuántos perros y gatos tenés a tu cargo hoy? [opción única]
   - 1
   - 2
   - 3 a 5
   - 6 o más
   > Meta: A. Corte: una mascota vs. varias (varios calendarios que se cruzan).

Q2. En los últimos 12 meses, ¿a alguna de tus mascotas le aplicaron alguna de estas cosas más de un mes después de cuando le tocaba? [grilla, opción única por fila]
   - Filas: Vacuna · Antiparasitario (pipeta, pastilla o collar)
   - Columnas: Sí · No, siempre en fecha · No sé · No le toca / no aplica
   > Meta: A (atraso de más de un mes)

Q3. ¿Sabés cuándo le toca la próxima a tu mascota? [grilla, opción única por fila]
   - Filas: Vacuna · Antiparasitario
   - Columnas: Sé la fecha o el mes · Lo sé más o menos · No sé cuándo le toca · No le toca / no aplica
   > Meta: A (no sabe cuándo toca)

Q4. Pensá en la **última vacuna** que le aplicaron a tu mascota. ¿Cómo te diste cuenta de que tocaba? [opción única]
   - Me avisó la veterinaria (WhatsApp, mensaje, mail o llamada)
   - Tenía una alarma o un evento en el calendario
   - Lo vi en la libreta sanitaria
   - Me acordé sin ningún aviso
   - Me lo recordó otra persona (familiar, pareja)
   - Fui a la veterinaria por otra cosa y me lo dijeron ahí
   - Me di cuenta tarde (por ejemplo, me lo pidieron en una guardería o en un viaje)
   - No me acuerdo
   - Nunca la vacuné / no aplica
   - Otro: ____
   > Meta: B (la pregunta de prueba registrada en overview.md)

Q5. Y con el **último antiparasitario** (pipeta, pastilla o collar), ¿cómo te diste cuenta de que tocaba? [opción única, mismas opciones que Q4, más "Me di cuenta porque apareció con pulgas o garrapatas"]
   > Meta: B (control con el antiparasitario, que vence más seguido)

Q6a. Hoy, ¿te llega algún aviso cuando se acerca la próxima vacuna o antiparasitario? [opción única]
   - Sí
   - No
   - No sé
   > Meta: B (si existe hoy un sistema que avisa, sin sugerir de dónde)

Q6b. ¿De dónde viene ese aviso? [opción múltiple, se muestra solo si Q6a = Sí]
   - De la veterinaria
   - De un calendario o una alarma que configuré yo
   - De una aplicación
   - De otra persona (familiar, pareja)
   - Otro: ____
   > Meta: B (qué sistema compite hoy). Dividida de la Q6 original por decisión propia, a partir de la devolución docente del 2026-12-09: la versión anterior mostraba "de una app" entre las opciones de la misma pregunta y podía sugerir la solución.

Q7. En los últimos 12 meses, ¿alguien te pidió el historial o la libreta de tu mascota fuera de tu veterinaria habitual (una guardia, otra veterinaria, una guardería, un viaje)? [opción única]
   - Sí, y la tenía a mano
   - Sí, y no la tenía o no se entendía → ¿Qué pasó? [abierta, opcional]
   - No me la pidieron
   - No me acuerdo
   > Meta: C (historial no disponible)

Q8. ¿Qué es lo más difícil para vos de mantener al día las vacunas y los antiparasitarios de tus mascotas? [abierta, opcional]
   > Meta: A y B. Leer motivos que la encuesta no mide (olvido, costo, no ver la necesidad) como insumo para las entrevistas; no se usa para calcular ninguna creencia.

## Datos sobre vos

D1. ¿En qué provincia vivís? [lista desplegable: las 23 provincias y CABA, más "Vivo fuera de Argentina" → fin de la encuesta]
   > Meta: marco muestral (país) y corte AMBA vs. interior

D2. ¿Qué edad tenés? [opción única: menos de 25 · 25–34 · 35–44 · 45–54 · 55–64 · 65 o más]
   > Meta: medir el sesgo del canal (red personal joven) y corte por edad

## Screening y opt-in (reclutamiento para entrevistas)

R1. ¿Trabajás en una veterinaria, un pet shop o una empresa de productos para mascotas? [sí / no] → si responde sí, no es candidato a entrevista con dueños (sí a la guía de clínicas)
   > Meta: interna. Quien trabaja en el rubro conoce el calendario y sesga la entrevista.

R2. ¿Estudiás o trabajás en producto, diseño UX o investigación de usuarios? [sí / no] → si responde sí, no es candidato a entrevista
   > Meta: interna. Descalificador más estricto (feedback docente, 2026-12-09). La difusión pasa por compañeros del curso y contactos del rubro: quien conoce el método anticipa lo que se busca y responde como entrevistador, no como dueño.

R3. ¿Aceptarías una charla de 30 minutos, por videollamada o teléfono, para contarnos más sobre cómo cuidás a tus mascotas? [sí / no]

R4. Si respondiste que sí, ¿cómo te contactamos? (WhatsApp o mail) [abierta, opcional, se muestra solo si R3 = sí]

R5. Consentimiento [casilla obligatoria, se muestra solo si R3 = sí]:
   ☐ Acepto que me contacten para coordinar esta charla y que mis respuestas se usen de forma agregada y anónima. Mis datos de contacto se usan solo para coordinar la charla, no se comparten con nadie, y puedo pedir que los borren en cualquier momento escribiendo al mismo contacto que me escriba.
   > Meta: interna. Consentimiento explícito (feedback docente, 2026-12-09; Ley 25.326 para los datos del dueño). Sin la casilla marcada, el contacto no se usa.

**Criterio de candidato a entrevista** (se aplica al armar el pool; no se le muestra al respondente): R1 = no, R2 = no, R3 = sí con R5 marcada, S2 = "Yo, principalmente" o "Lo comparto", S3 = "Son míos" o "Las dos cosas", y en Q2 al menos una fila distinta de "No le toca / no aplica" (tiene un episodio reciente para contar).

> Para la agenda: las entrevistas priorizan a quienes contradicen las creencias (los que ya tienen aviso y nunca se atrasan) y a quienes tuvieron atrasos.

## Distribución

| Canal | A quién llega | Alcance aprox. | Link |
|---|---|---|---|
| Grupos de WhatsApp personales (completar nombres: familia, amigos, ex compañeros) | Familia y amigos, de varias edades. Con el pedido de reenvío ("si tenés perro o gato respondela, y si no, pasásela a alguien que tenga") llega a dueños mayores y de otras zonas. Sobrerrepresenta a quienes se llevan bien con vos, que contestan con buena voluntad. | Desconocido (los dos canales juntos, menos de 150) | Un link por grupo: `?canal=wa-{grupo}` (por ejemplo `?canal=wa-familia`). Los reenvíos conservan el link del grupo de origen. |
| Historia de Instagram (cuenta personal) | Seguidores jóvenes y muy digitales, concentrados en AMBA: el perfil de Camila. Subrepresenta al interior, a dueños mayores o menos digitales (Héctor) y a quienes no entran seguido. | Desconocido | `?canal=instagram` |

- **Sesgo declarado:** sale solo por canales propios (WhatsApp e Instagram). Los resultados se leen como **direccionales** y no representan a los dueños de todo el país, aunque el screening admita todas las provincias. El corte AMBA vs. interior (D1) probablemente no tenga muestra suficiente.
- **n objetivo:** 30 respondentes con mascotas propias (S3) para calcular A y B. Los cortes por especie y por cantidad de mascotas son direccionales. Las personas en tránsito se reportan aparte, sin n objetivo.
- **Huecos de la muestra y su canal previsto** (si se suman, cada uno con su link): interior → grupo de Facebook de adoptantes o de mascotas de Rosario o Córdoba (`?canal=fb-interior`); mayores o poco digitales y "resueltos" fuera de redes → una veterinaria que reenvíe el link a su lista de WhatsApp (`?canal=vet`), sabiendo que subestima el atraso.
- **Alcance vs. n objetivo:** con menos de 150 personas alcanzadas y una respuesta de entre 20% y 30%, se esperan entre 30 y 45 respuestas antes del screening. Alcanza justo para las 30 con mascotas propias, sin margen. Si el 17/12 hay menos de 20, se suma un segundo canal (grupos de Facebook de mascotas del interior) con su propio link.
- **Piloto (antes de publicar, hasta el 2026-12-12):**
  - **Con quién:** 3 a 5 personas con perro o gato, distintas entre sí: al menos una mayor de 55, una con más de una mascota y una que no sea del curso.
  - **Cómo:** que la respondan en el celular mientras la mirás, en persona o por videollamada, y que digan en voz alta lo que piensan. No expliques nada mientras responden: anotá dónde dudan, qué releen y qué preguntan.
  - **Qué mirar:** si se entiende "más de un mes después" (Q2); si distinguen vacuna de antiparasitario (Q2, Q3, Q5); si encuentran su caso entre las opciones de Q4 o terminan en "Otro"; si la nueva Q7 se entiende ("fuera de tu veterinaria habitual"); y cuánto tardan en total.
  - **Regla de cambio:** si 2 o más dudan en la misma pregunta, se reescribe y se prueba de nuevo con 1 o 2 personas. Si tardan más de 6 minutos, se recorta.
  - **Las respuestas del piloto no entran en la muestra:** usar el link `?canal=piloto` y descartarlas en el análisis.
- **Primera revisión:** jueves 2026-12-17.
- **Cierre:** abierta hasta llegar al n objetivo.
