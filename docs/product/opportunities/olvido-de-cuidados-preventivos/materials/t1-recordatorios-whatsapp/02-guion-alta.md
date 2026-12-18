# T1 · Guion de alta (por WhatsApp)

Prueba: T1 `recordatorios-whatsapp` (concierge) · [solution-tests.md](../../solution-tests.md)

Lo usa la persona del equipo que hace de "servicio". Los mensajes entre comillas se mandan **tal cual**. Lo que está en *cursiva* es para quien opera y no se manda.

*Si responde con **audios**, transcribilos en la planilla con el prefijo `(audio)` y seguí igual que con un texto. El tiempo de transcripción entra en los minutos de alta (M2, ensayo 2026-12-14).*

*Antes de empezar, anotá en la planilla de participantes la hora del primer mensaje del paso 1. Al terminar el paso 6, anotá la hora de cierre. La diferencia son los "minutos de alta". Es una observación, no la prueba de usabilidad.*

## 1. Consentimiento

> "¡Hola! Antes de empezar te cuento qué datos te vamos a pedir y qué hacemos con ellos:
>
> • Te pedimos la especie, la edad y las fechas de la última vacuna y el último antiparasitario de cada mascota, y tu nombre y este número.
> • Los usamos solo para mandarte los avisos durante la prueba y para analizar los resultados **de forma agregada y anónima** (nunca con tu nombre).
> • Solo los ve el equipo de [nombre del equipo / curso].
> • La prueba dura unas 6 semanas. Cuando termina, **borramos tus datos de contacto dentro de los 30 días**.
> • Podés pedir la baja o que borremos tus datos en cualquier momento escribiendo BAJA. (Ley 25.326 de Protección de Datos Personales.)
>
> ¿Estás de acuerdo? Respondé SÍ para empezar."

*Sin un "sí" explícito no se sigue. Anotá la fecha del consentimiento.*

## 2. Mascotas

> "¿Cuántos perros o gatos propios tenés? (Sin contar animales en tránsito.)"

*Si tiene animales en tránsito o de refugio, no se cargan. Para cada mascota propia, repetí el paso 3.*

## 3. Carga de cada mascota

Una pregunta por mensaje. Esperá la respuesta antes de mandar la siguiente.

> "¿Cómo se llama y es perro o gato?"

> "¿Qué edad tiene, más o menos?"

> "¿Te acordás cuándo fue su última vacuna? Con el mes alcanza. Si lo tenés anotado en la libreta, fijate ahí. Si no sabés, decime 'no sé', no pasa nada."

> "¿Y el último antiparasitario? Contame cuándo fue y qué le diste (pipeta, pastilla, collar…, si te acordás la marca mejor)."

*Si dice que no le da antiparasitario **porque el veterinario le indicó que no hace falta**, anotá `no_aplica_vet` para ese cuidado y no repreguntes (M4).*

> "¿Tenés anotada en la libreta la fecha de la **próxima** vacuna o del próximo antiparasitario? Si es así, ¿cuál es?"

*Si no sabe una fecha, anotá `no sabe`. **Nunca completes ni estimes una fecha por tu cuenta.** El cálculo se hace después, con la tabla de frecuencias (ver guion del operador). Un cuidado con la última fecha en `no sabe` y sin próxima fecha en la libreta **no recibe recordatorio**: se anota como `sin_fecha_base` en la planilla de participantes (M1).*

*Si te manda una **foto de la libreta**, no la interpretes: no sos veterinario. Usá solo una fecha que se lea sin dudas y sin interpretar stickers ni abreviaturas. Si no la hay, anotá `no sabe` (M3).*

## 4. Lo que hace hoy

> "¿Hoy te avisa alguien cuando le toca algo? Por ejemplo, la veterinaria por WhatsApp, una alarma en el celu, alguien de la familia…"

*Si dice que le avisa la veterinaria, repreguntá:*

> "¿Te avisa también del antiparasitario o solo de la vacuna?"

> "¿Tenés la próxima fecha anotada en algún lugar de tu casa que veas todos los días? Una tarjeta, un imán o un papel en la heladera, por ejemplo."

*Anotá en la planilla de participantes:*
- *`recibe_aviso`: todos los que correspondan, unidos con `+` (por ejemplo, `veterinaria+alarma_propia`). Valores: `nadie`, `veterinaria`, `alarma_propia` (alarma, calendario o agenda propia), `otra_persona` (M5).*
- *`vete_avisa_antiparasitario`: sí / no / no_aplica.*
- *`fecha_a_la_vista`: **sí** solo si la próxima fecha está en algo que se ve todos los días **sin abrir nada** (heladera, pared, tarjeta o imán a la vista). La agenda, la libreta, el celular o un cuaderno **no cuentan** (M6).*

## 5. Causa declarada

Se pregunta siempre, **antes de cualquier recordatorio**:

> "Una última pregunta: la última vez que se te pasó una vacuna o un antiparasitario, ¿qué pasó?"

*No sugieras opciones. Si no le pasó nunca, aceptalo y no insistas. Copiá la respuesta textual en `causa_alta_texto` y codificala en `causa_alta`:*

| Código | Cuándo |
|---|---|
| `olvido` | se le pasó la fecha, no se acordó |
| `plata` | no tenía la plata o lo postergó por el costo |
| `no_veia_necesidad` | no le pareció necesario o urgente |
| `coordinacion` | creía que se ocupaba otra persona (pareja, familia, paseador…) |
| `nunca_se_paso` | dice que nunca le pasó |
| `otra` | cualquier otra cosa (anotá cuál en el texto) |

*Si menciona más de una causa, codificá la primera que nombra y copiá el resto en el texto.*

## 6. Submuestra de verificación y cierre

*Se ofrece a todos, en el orden en que se dan de alta. Entran los **primeros 5 que aceptan**. Cuando ya hay 5, no se ofrece más.*

> "Listo, ya tenemos todo. Unos días antes de cada vencimiento te va a llegar un mensaje por acá.
>
> Algo opcional: cuando nos cuentes que ya lo hiciste, ¿te animarías a mandarnos una foto de la caja del antiparasitario, del sello en la libreta o de la confirmación del turno? Sin personas ni datos de otras personas en la foto. La borramos junto con el resto de los datos. Si preferís no hacerlo, no pasa nada."

*Anotá `submuestra_verificacion` (sí / no) y el orden en que aceptó.*

*Si ya hay 5 en la submuestra, el cierre es solo:*

> "Listo, ya tenemos todo. Unos días antes de cada vencimiento te va a llegar un mensaje por acá."

*Anotá la hora de cierre.*
