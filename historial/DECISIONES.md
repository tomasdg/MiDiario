# Historial de decisiones

Registro cronológico de decisiones editoriales y técnicas, comentarios del lector y fe de erratas. Cada entrada lleva fecha. Los errores de contenido se repiten en la sección "Fe de erratas" de la edición siguiente.

Origen: este repositorio es un fork de El Diario de Yrigoyen. Se conservan las reglas editoriales, la maquetación y el preflight; cambian el lector, los temas, la periodicidad y la entrega.

## Adaptación inicial — 20 de octubre de 2026

- Nombre: **El Diario Semanal de Tom**. Lugar: Villa Urquiza, Buenos Aires.
- Periodicidad diaria, cierre 07:00 hora argentina, todos los días.
- Cuatro páginas A4: portada; inteligencia artificial; tecnología y empresas; impresión 3D con dólar oficial, clima, glosario y fuentes.
- Se eliminan Boca, criptomonedas, Córdoba, educación, ciencia, disco, microrelato y poesía.
- Se lee por mail: el PDF se sube a OneDrive y se envía un mail con titulares, dólar y link. El PDF se mantiene apto para imprimir.
- Corre en la nube como tarea programada de Claude, sin PC encendida. El registro anti-repetición de cada edición se guarda en OneDrive.

## Pedidos del lector — 20 de octubre de 2026

- El diario pasa a llamarse **El Diario Semanal de Tom**.
- Se agrega la sección **Claude Tips**: un tip novedoso de la comunidad por día, en un recuadro al pie de la página de IA.

## Corrección de maquetación — 20 de octubre de 2026

- El lector vio en su pantalla la agenda de portada superpuesta con las llamadas. Causa: la página web usaba las fuentes de su computadora, más anchas que las del armado, y el preflight no comparaba las llamadas de portada.
- Se incrustan las fuentes (Lora e Inter) en el HTML, el PDF y la página web, así el control y la pantalla del lector usan la misma tipografía.
- El preflight ahora revisa llamadas, agenda y la nota principal de portada, y el cuerpo de la principal entra en el ajuste automático.

## Datos no disponibles — 21 de octubre de 2026

- En la corrida programada de la edición Nº 2, WebFetch no pudo leer DolarApi ni MET Norway (dos intentos cada una). Se publicó "dato no disponible" para dólar y clima, sin inferir valores.
- `datos.js`, `render.js` y el esquema ahora aceptan una edición sin pronóstico (clima con `dias` vacío y su propio `no_disponible`), en lugar de cortar el armado.

## Pedidos del lector — 21 de octubre de 2026

- El diario pasa a llamarse **De Villa Urquiza al Mundo** (antes "El Diario Semanal de Tom"), porque sale todos los días. El PDF cambia de nombre desde la edición Nº 2; los registros anteriores no se tocan.
- Dólar: como el diario cierra antes de que abra el mercado (10:00), se publica siempre la cotización de cierre del último día hábil, aclarado en la tabla. No es un dato faltante.
- Clima: no se acepta "no disponible" sin agotar la cadena de respaldo del procedimiento (MET Norway con dos URLs, control de `updated_at` por cachés viejas y, si hace falta, el pronóstico del SMN u otro servicio reconocido).
- La edición Nº 2 se rearmó con el nuevo nombre, el dólar de cierre del martes 20 ($ 1.495 / $ 1.545) y el pronóstico de MET Norway de las 08:23.

## Resumen semanal para NotebookLM y YouTube — 21 de octubre de 2026

- Pedido del lector: con las ediciones de la semana, armar material para que NotebookLM haga un podcast o video y subir un video por semana a YouTube.
- NotebookLM no tiene conector ni API pública: Claude arma la fuente y las instrucciones de personalización; el lector genera el video y lo sube a mano. El guion lo hace NotebookLM.
- Tarea programada aparte, los domingos (`pipeline/SEMANAL.md`), con página propia de link fijo.

## Datos de respaldo — 22 de octubre de 2026

- Edición Nº 3: WebFetch no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (el permiso para esas URLs no se concedió a tiempo en la corrida programada). Se siguió la cadena de respaldo: dólar de cierre del miércoles 21 según Ámbito ($ 1.495 / $ 1.545) y pronóstico de Meteored.
- `datos.js` acepta `dolar_fuente` en `comentarios.json` y la página de cierre muestra esa fuente en lugar de "DolarApi" fijo.

## Datos de respaldo — 23 de octubre de 2026

- Edición Nº 4: otra vez WebFetch no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada; dos intentos en DolarApi). Dólar de cierre del jueves 22 según Ámbito ($ 1.500 / $ 1.550). Clima: pronóstico del SMN publicado por La Nación y viento del fin de semana de Meteored.

## Datos de respaldo y control del dólar — 25 de octubre de 2026

- Edición Nº 6: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 23 según El Cronista ($ 1.500 / $ 1.550). Clima: SMN vía La Nación para hoy y Meteored para los días siguientes.
- `verificar.js`: el control `dolar_corte_viejo` (36 horas) fallaba los domingos y lunes, aunque la regla es publicar el cierre del último día hábil. Ahora suma 24 horas por cada sábado o domingo entre el corte y el cierre.

## Datos de respaldo — 26 de octubre de 2026

- Edición Nº 7: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 23 según La Nación ($ 1.500 / $ 1.550). Clima: SMN vía La Nación para hoy y Meteored para los días siguientes.

## Datos de respaldo — 27 de octubre de 2026

- Edición Nº 8: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del lunes 26 según La Nación ($ 1.510 / $ 1.560), coincidente con El Destape. Clima: pronóstico de Meteored para los cuatro días; sin dato de viento máximo para hoy.

## Datos de respaldo — 28 de octubre de 2026

- Edición Nº 9: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 27 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía Ámbito, Infocampo y Perfil de miércoles a viernes; Meteored para el sábado.

## Datos de respaldo — 29 de octubre de 2026

- Edición Nº 10: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 28 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía La Nación (jueves y viernes) y Canal 26 (sábado y domingo); sin lluvia en mm ni viento máximo salvo hoy.

## Datos de respaldo — 30 de octubre de 2026

- Edición Nº 11: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del jueves 29 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía La Nación (viernes y sábado) e Infobae (domingo y lunes); lluvia y viento de Meteored.

## Datos de respaldo — 31 de octubre de 2026

- Edición Nº 12: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 30 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía La Nación (sábado), Ciudad.com (domingo) y El Cronista (lunes y martes); sin lluvia en mm ni viento máximo salvo hoy.

## Datos de respaldo — 1 de noviembre de 2026

- Edición Nº 13: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 30 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía Canal 26 para los cuatro días y Vive Click (lluvia de hoy); sin viento máximo salvo hoy.

## Datos de respaldo — 2 de noviembre de 2026

- Edición Nº 14: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 30 según Ámbito ($ 1.510 / $ 1.560). Clima: SMN vía Cadena 3/NA para los cuatro días y La Nación (lluvia y viento de hoy); sin lluvia en mm ni viento máximo salvo hoy.

## Datos de respaldo — 3 de noviembre de 2026

- Edición Nº 15: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del lunes 2 según Ámbito ($ 1.515 / $ 1.565). Clima: pronóstico extendido del SMN vía La Nación para los cuatro días y viento de hoy; sin lluvia en mm ni viento máximo salvo hoy.

## Datos de respaldo — 4 de noviembre de 2026

- Edición Nº 16: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 3 según Ámbito ($ 1.520 / $ 1.570), coincidente con El Destape. Clima: SMN vía La Nación para hoy y Cadena 3 de jueves a sábado; sin lluvia en mm ni viento máximo salvo hoy.
- Claude Tip: la variable CLAUDE_CODE_SUBAGENT_EFFORT (2.1.316) se verificó en dos copias del changelog (Gradually.ai y DEV Community); la página oficial de changelog devuelta a WebFetch estaba desactualizada (llegaba a 2.1.311).

## Datos de respaldo — 5 de noviembre de 2026

- Edición Nº 17: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 4 según Ámbito ($ 1.520 / $ 1.570), coincidente con Diario Río Negro. Clima: SMN vía Clarín/Vive Click para hoy y Meteored (actualizado el 4/11 08:30) de viernes a domingo, con lluvia y viento.
- En esta corrida WebFetch sólo abrió URLs que habían aparecido antes en resultados de WebSearch; las demás quedaron bloqueadas por permiso. Varias notas se apoyan por eso en medios secundarios (The Hacker News, TradingKey, BigGo Finance) en lugar de las fuentes primarias (OpenAI, Arm, Qualcomm), que no se pudieron abrir.
- Claude Tip: las entradas 2.1.317 y 2.1.318 del changelog se verificaron en Gradually.ai y Releasebot; la documentación oficial de code.claude.com no se pudo abrir.

## Datos de respaldo — 6 de noviembre de 2026

- Edición Nº 18: WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del jueves 5 según Uno Entre Ríos/Examedia ($ 1.520 / $ 1.570), coincidente con El Destape y MinutoYA. Clima: SMN vía La Nación para hoy y Meteored (actualizado el 4/11) de sábado a lunes; sin lluvia en mm salvo hoy.
- Como en la edición anterior, WebFetch sólo abrió URLs aparecidas antes en resultados de WebSearch: las notas de OpenAI y Anthropic se apoyan en TechCrunch, 9to5Mac, The Next Web, The Decoder y otros medios secundarios.

## Datos de respaldo — 25 de noviembre de 2026

- Edición Nº 29. El repositorio no tiene las ediciones Nº 19 a 28 (7 al 24 de noviembre): la página publicada mostraba la Nº 28 del 24/11, así que esas corridas no lograron subir su commit. La numeración y la anti-repetición se tomaron de esa página (variación del dólar contra la Nº 28: venta $ 1.600). En esta corrida `git push` y la escritura por la integración de GitHub dieron 403; el commit quedó sólo en la sesión. WebFetch otra vez no pudo leer DolarApi (dos intentos), las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 24 según Ámbito ($ 1.565 / $ 1.615), venta coincidente con MinutoYA y Cadena 3. Clima: pronóstico extendido del SMN vía Canal 26 (22/11) y Perfil (25/11); sin viento máximo salvo el sábado.
- `diario.css`: las tarjetas de clima de la página 4 usan `minmax(0, 1fr)` y guionado, porque «Parcialmente nublado» ensanchaba la columna 4 px.

## Datos de respaldo — 26 de noviembre de 2026

- Edición Nº 30: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 25 según DataeNe ($ 1.580 / $ 1.630), coincidente con La Voz del Chaco; venta también en MinutoYA y GualeDigital. Clima: pronóstico extendido del SMN vía La Nación (25/11), sin alertas para la Ciudad; viento máximo por rango del SMN.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las notas se apoyan en esas fuentes.
- `diario.css`: `.bajada` lleva `break-inside: avoid`, porque las bajadas se partían entre columnas y dejaban el título separado de su texto.

## Datos de respaldo — 27 de noviembre de 2026

- Edición Nº 31: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del jueves 26 según DiarioYA ($ 1.575 / $ 1.625), coincidente con Radio LV11. Clima: SMN vía La Nación (27/11 00:01) para hoy y Derecha Diario (26/11) de sábado a lunes, coincidente con El Cronista; viento máximo según Vive Click (7 a 22 km/h), sin dato para el lunes.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; varias notas se apoyan en medios secundarios (Reuters y Bloomberg vía terceros).
- Claude Tip: la opción de stdin de `claude mcp add-json` (2.1.327) se verificó en AI Parabellum y Claudexia; la página oficial de changelog que devuelve WebFetch sigue sin las versiones de noviembre.

## Datos de respaldo — 28 de noviembre de 2026

- Edición Nº 32: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 27 según Ámbito ($ 1.575 / $ 1.625), coincidente con Examedia/Río Negro; venta también en MinutoYA. Clima: SMN vía Perfil (28/11 05:30) de sábado a lunes y Derecha Diario (27/11) para el martes; viento máximo sólo para el sábado, sin lluvia en mm para lunes y martes.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas antes en resultados de WebSearch; varias notas se apoyan en medios secundarios (Bloomberg, CNBC, FT y Wired vía terceros).
- Claude Tip: la sección de conectividad de «claude doctor» (2.1.331) se verificó en Releasebot, Havoptic y Gradually.ai; la página oficial de changelog que devuelve WebFetch sigue llegando sólo a 2.1.311. La URL de Gradually.ai no se cita porque ya se usó el 4/11 (el preflight la marca como tip repetido).
- La acción de Anthropic volvió a superar su precio de salida (nota de empresas), lo que actualiza la nota del 25/11; no es una errata.

## Pedido del lector — 25 de noviembre de 2026

- Se deja de cubrir **impresión 3D**. Se mantienen las cuatro páginas: la 3 pasa a ser **Empresas** (tres columnas) y la 4, **Tecnología** en dos columnas más la columna de dólar, clima, glosario y fe de erratas (`tecnologia_cierre` en `config/edicion.json`).
- Se borra `pipeline/prompts/impresion3d.md`; `tecnologia_empresas.md` pide 11 a 14 notas repartidas entre las dos páginas. El esquema conserva `impresion3d` para validar ediciones viejas.

## Podcast en Spotify con episodios numerados — 25 de noviembre de 2026

- El resumen semanal se publica como podcast en Spotify, no en YouTube.
- Título de cada episodio: "Ep. N · <titular>", con un titular corto y atractivo (ejemplo del lector: "Las urnas le pegaron a la IA").
- El número se calcula por fecha: Ep. 4 es el domingo 29/11/2026 y suma uno por semana (confirmado por el lector).

## Fe de erratas pendiente

(ninguna)

## Datos de respaldo — 29 de noviembre de 2026

- Edición Nº 33: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 27 según La Nación (vivo, 17:55) y Que Pasa Salta ($ 1.575 / $ 1.625), venta coincidente con MinutoYA y Panorama Directo; sin variación contra la Nº 32. Clima: SMN vía Crónica (28/11) para los cuatro días, coincidente con La Nación (29/11) para hoy y con Derecha Diario; sin lluvia en mm para martes y miércoles.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; varias notas se apoyan en medios secundarios (AI.info, News for Agent, CVE Brief) y la nota principal en TechCrunch más la publicación de Edwin Arbus que cita.
- Claude Tip: el plazo de 30 días de /loop (2.1.330) se verificó en Claude Updates y AI Drops; la guía oficial de tareas programadas que devuelve WebFetch todavía dice 7 días, así que el tip aclara que las tareas creadas antes de esa versión siguen venciendo a los 7.

## Datos de respaldo — 30 de noviembre de 2026

- Edición Nº 34: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 27 según Ámbito y Que Pasa Salta ($ 1.575 / $ 1.625), venta coincidente con MinutoYA; sin variación contra la Nº 33. Clima: SMN vía La Nación (30/11) para hoy y C5N (30/11) de martes a jueves; sin lluvia en mm ni viento máximo salvo hoy. Alerta amarilla por calor para la provincia de Buenos Aires (La Nación); no queda claro si incluye la Ciudad.
- El cambio de temas del 25/11 (página 3 Empresas, página 4 Tecnología) ya estaba en el repositorio; no hubo que aplicarlo.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch. Varias candidatas de los resúmenes diarios resultaron viejas (la financiación de US$ 63.000 millones de Broadcom para Anthropic es de octubre) y se descartaron.
- Claude Tip: el hook PreSkillShellCommand (2.1.332) se verificó en AI Parabellum, Gradually.ai y Releasebot (texto literal del registro de cambios); sólo se cita AI Parabellum porque las otras dos URLs ya se usaron en tips anteriores. La documentación oficial de hooks no se pudo abrir. Se descartó un tip sobre /tasks porque la guía oficial no lo documenta.

## Datos de respaldo — 1 de diciembre de 2026

- Edición Nº 35: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del lunes 30 según Ámbito, El Litoral y Canal 26 ($ 1.580 / $ 1.630), coincidentes; +$ 5 contra la Nº 34. Clima: SMN vía Canal 26 y A24 (coincidentes) para los cuatro días; viento de hoy, SMN vía La Nación y Perfil. Ámbito daba 31° de máxima para hoy y 18° de mínima para miércoles y viernes; se usaron los valores en que coinciden dos medios.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las de los resúmenes diarios (blog de OpenAI, NPR, Al Jazeera, CNBC) quedaron bloqueadas y se buscaron fuentes alternativas.
- Claude Tip: el cambio de --allowedTools/--tools (2.1.333) se verificó en el registro de cambios oficial (code.claude.com), en Claude Updates y en Neomanex. No se cita la URL oficial porque ya se usó el 24/10 (el preflight la marca como tip repetido). Se descartó un tip sobre REVIEW.md en /code-review porque el registro oficial no lo menciona.
- Se descartaron por espacio las notas de Google (historial sin entrenamiento de IA y verificación por SMS) y el préstamo de Crux AI.

## Datos de respaldo — 2 de diciembre de 2026

- Edición Nº 36: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 1 según El Litoral ($ 1.590 / $ 1.640), venta coincidente con MinutoYA; +$ 10 contra la Nº 35. Clima: SMN vía La Derecha Diario para los cuatro días; para hoy La Nación (SMN) da 24° de máxima y La Derecha Diario 25° (se usó 25°, que coincide con lo que dieron Canal 26 y A24 ayer). Sin lluvia en mm ni viento salvo las ráfagas de hoy.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch. Se descartaron: el resultado de OpenAI sobre multiplicación de matrices (es de octubre), la falla de firmware EDK II hallada por Anthropic (publicada en octubre) y la nota del College Board (por espacio).
- Claude Tip: /autocompact y la fila de /config (2.1.334) se verificaron en el registro de cambios oficial (code.claude.com), en Classmethod y en KongchangAI. Se descartó un tip sobre REVIEW.md por carpeta en /code-review porque la documentación oficial de revisión local dice que no lee REVIEW.md, en contradicción con el registro de cambios.

## Datos de respaldo — 3 de diciembre de 2026

- Edición Nº 37: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 2 según NegociosAR y Villa Mercedes Info ($ 1.590 / $ 1.640), igual que el indicador de El Cronista; El Litoral publicó $ 1.595 / $ 1.645. Sin variación contra la Nº 36. Clima: SMN vía El Cronista para jueves y viernes (24°/12° y 30°/15°, 0% de lluvia, viento hasta 22 km/h) y Cadena 3 para sábado y domingo (sin fuente citada). Cadena 3 daba 29° para hoy; se usó el SMN.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; varias notas se apoyan sólo en AI.info. Se descartaron por fuentes bloqueadas o sin fecha: la ronda de OpenAI a US$ 1,25 billones, la alianza Nvidia-Cerebras, la financiación de SpaceX y CoreWeave, la falla de Docker Sandboxes y la integración de anteojos Meta en autos Mercedes. El breve de Veeam y HFS salió por espacio.
- Claude Tip: «claude mcp add --web» (2.1.335) se verificó en el registro de cambios oficial y en Havoptic; la página oficial no se cita por la regla de tip repetido. La sintaxis exacta del comando no figura en las fuentes, así que el tip remite a «claude mcp add --help».


## Datos de respaldo — 4 de diciembre de 2026

- Edición Nº 38: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del jueves 3 según Uno Entre Ríos y El Litoral ($ 1.595 / $ 1.645), venta coincidente con MinutoYA; +$ 5 contra la Nº 37. Clima: SMN vía El Cronista (dos notas del 3 y 4/12) para los cuatro días; Minuto Uno daba 29°/19° para el sábado y 20° de mínima para domingo y lunes. Sin lluvia en mm; viento 13 a 22 km/h y ráfagas de 42 a 50 km/h el viernes a la noche.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Como en ediciones anteriores, WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las que venían de resúmenes diarios quedaron bloqueadas. Se descartaron por fuente inaccesible o fuera de ventana: Gemini 4 Live, MedGemma 2, Crashtral de Mistral, FrontierCS 2, la ronda de Aikido, Discovery Loop, la venta de Character.AI y Claude para Apple Watch (del 1/12). Las caídas de Guidewire, UiPath, Veeva y Samsara se apoyan sólo en News Minimalist.
- Claude Tip: CLAUDE_CODE_WEBFETCH_SILENCE_MS (2.1.336) se verificó en Claude Updates y en AI Daily (rclabs), que reproduce las notas de la versión de GitHub; la documentación oficial no se pudo abrir.

## Datos de respaldo — 5 de diciembre de 2026

- Edición Nº 39: WebFetch otra vez no pudo leer DolarApi, MET Norway (primera URL) ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del viernes 4 según Ushuaia24 ($ 1.595 / $ 1.645), venta coincidente con MinutoYA; sin variación contra la Nº 38. El Esquiú publicó $ 1.575 / $ 1.625 a las 14:15 (dato intradiario, no de cierre). Lunes 7 no laborable y martes 8 feriado: la próxima cotización es la del miércoles 9. Clima: SMN vía La Nación (5/12) para los cuatro días, coincidente con Crónica; Perfil daba 35° para el lunes y 32° para el martes. Ráfagas de 50 km/h el sábado temprano según Perfil. Sin lluvia en mm.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las que venían de resúmenes diarios quedaron bloqueadas. Se descartaron por fuente inaccesible: Mistral Crashtral (MarkTechPost, Quartz, TechRepublic y technology.org fallaron), Claude Science (es de junio), el pedido de la UE ya conocido de octubre; por fuera de la ventana de 48 horas: Foxconn/WhiteArmor (30/11), 1Password (25/11), la alerta de Telegram por iPhone viejos (27/11–1/12), el señuelo de AWS con ARTEX (13/11). La nota de la UE contra OpenAI y Anthropic se apoya sólo en el resumen de explainx.ai de la nota de Bloomberg.
- No se pudo verificar en una fuente del 4/12 la meta de ingresos incumplida de OpenAI (WSJ): los resultados de búsqueda devolvían la nota de abril.
- Claude Tip: «/plugin install» con dirección de Git (2.1.337) se verificó en AI Agent News y KongchangAI, más el resumen automático de agents-radar; el registro oficial de cambios y la documentación de plugins no se pudieron abrir (permiso no concedido).

## Datos de respaldo — 6 de diciembre de 2026

- Edición Nº 40: WebFetch otra vez no pudo leer DolarApi ni la primera URL de MET Norway (permiso no concedido a tiempo); la segunda URL de MET Norway y el SMN no se intentaron porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del viernes 4 ($ 1.595 / $ 1.645, Ushuaia24 y MinutoYA, registrado en la Nº 39), coincidente con la apertura del 4/12 en DolarHoy; sin variación. Clima: SMN vía Infobae y Canal 26 (6/12), coincidentes para domingo a martes; miércoles sólo Canal 26. Sin lluvia en mm.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch. Quedaron bloqueadas: Nature y Unite.AI (refutación de Poincaré de OpenAI), MarkTechPost (Qwen4), The Decoder, Bloomberg (Hon Hai, Nvidia/Taiwán, cifrado), CNBC, NYT, Mashable (eBay y juguetes con IA), TechCrunch. Se descartaron por fuera de la ventana: Salesforce SOV-Omni-1-Mini (3/12), destilación de Gemini 4 (3/12), Android de diciembre (3/12), freno de envíos de Compal y Asus (2/12). Las notas de Kaplan, Zamir-Williams y la ley AB 1609 se apoyan sólo en AI Weekly; la de ingresos de OpenAI, sólo en StockAnalysis (sobre el WSJ).
- Por espacio salieron el breve de fallas críticas de CVE Brief y la nota de AMD sobre Qwen4 (su dato quedó en la nota de Qwen4).
- Claude Tip: «click to view» de Claude Code 2.1.335 verificado en Claude Updates, Classmethod y AI Daily (texto de las notas de la versión de GitHub); la documentación oficial no se abrió.

## Datos de respaldo — 7 de diciembre de 2026

- Edición Nº 41: WebFetch otra vez no pudo leer DolarApi ni la primera URL de MET Norway (permiso no concedido a tiempo); la segunda URL de MET Norway y el SMN no se intentaron porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del viernes 4 ($ 1.595 / $ 1.645), coincidente con Perfil (4/12, 14:35) y DolarHoy (4/12, 10:40); sin variación. Lunes 7 no laborable y martes 8 feriado. Clima: SMN vía Canal 26 y Panorama País (coincidentes para los cuatro días) y La Nación para hoy; La Nación descarta lluvias el lunes y los otros dos daban 10 a 40% en la madrugada. Sin lluvia en mm.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Fin de semana con pocas novedades: se admitieron hechos del viernes 4 (Solidigm, YouTube, Chronos-3, Intel) y anuncios del 3 cubiertos el fin de semana (STMicroelectronics–PICadvanced, Hiverge), con la fecha real en cada nota. WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; quedaron bloqueadas Bloomberg (Hon Hai, WHI Holdings, SoftBank), TechCrunch (testimonio de Huang), Guardian/TNW (jefe del MI6), Nikkei (Daiichi Life y Mythos), Unite.AI y Nature (prueba de OpenAI sobre Poincaré), Pandaily (MiniCPM5) y The Decoder (informe de METR). Se descartaron por fuente inaccesible: la caída del riesgo crediticio de SoftBank, la postergación de la salida a bolsa de WHI Holdings y la interrupción de Standard Chartered.
- Se sacó la nota de PingIDM porque la Nº 40 ya la había publicado con la misma fuente (aviso del preflight).
- Claude Tip: no había una novedad de versión reciente con fuente nueva verificable (las de 2.1.334 a 2.1.337 ya se citaron en tips de los últimos 30 días y el evento «Interrupt» del registro de cambios no figura en la referencia de hooks). Se eligió el hook PostToolUse para correr el linter, verificado en la referencia oficial de hooks en español (code.claude.com/docs/es/hooks).

## Datos de respaldo — 8 de diciembre de 2026

- Edición Nº 42: WebFetch otra vez no pudo leer DolarApi ni las dos URLs de MET Norway (permiso no concedido a tiempo); el SMN no se intentó porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del viernes 4 ($ 1.595 / $ 1.645), coincidente con Perfil (4/12, 14:35) y DolarHoy (4/12, 10:40); sin variación. Lunes 7 no laborable y martes 8 feriado: la próxima cotización es la del miércoles 9. Clima: SMN vía La Nación para hoy (27°/19°, coincidente con su nota de alertas, que no incluye a la Ciudad) y La Derecha Diario de miércoles a viernes; Meteored (vía Examedia) da 70% de tormentas el miércoles contra 10 a 40% del SMN. Sin lluvia en mm.
- Preflight: el control de antigüedad del dólar sólo descontaba sábados y domingos y marcaba 87 horas por el fin de semana largo. Se agregó `dolar.dias_sin_mercado` en `config/edicion.json` (feriados y no laborables sin mercado de cambios) y `verificar.js` los descuenta igual que el fin de semana. Hay que sumar los feriados de 2027 cuando se publique el calendario.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las de los resúmenes diarios quedaron bloqueadas (Nature, arcprize.org/blog, TechCrunch, Cohere blog, Investing.com y los comunicados de Stock Titan). Varias notas se apoyan en resúmenes (Digest AI, Stock Titan, The Neuron), con la aclaración en «incertidumbres». La caída de las negociaciones Tesla-SpaceX que daba The Motley Fool el 7/12 no se pudo confirmar en otra fuente y se descartó; también la nota del Assure Act de California (por espacio), el plan de IA de Brasil (es de agosto), United Airlines contra agentes de IA (es de noviembre) y Devin Security (noviembre).
- Claude Tip: el selector de carpetas de Remote Control (2.1.339) se verificó en el registro de cambios oficial y en las versiones de GitHub; la documentación de Remote Control todavía no lo describe, así que los pasos se apoyan en el registro de cambios y en los comandos documentados («claude rc», «--spawn worktree»).

## Datos de respaldo — 9 de diciembre de 2026

- Edición Nº 43: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar: sigue valiendo el cierre del viernes 4 ($ 1.595 / $ 1.645, registrado en la Nº 39); lunes 7 no laborable y martes 8 feriado, hoy vuelve el mercado a las 10. Clima: SMN vía La Nación (8/12 19:00 y 9/12 00:06) para hoy, 27°/21° con lluvias y tormenta débil, 40 a 70% a la noche; Canal 26 (7/12, etiquetado SMN) para jueves a sábado. Las alertas naranja y amarilla del SMN no incluyen a la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; quedaron bloqueadas, entre otras, Help Net Security, 404 Media, CNBC, Bloomberg, TechCrunch, The Verge, Digital Trends (BBC), BleepingComputer y la carta de interoperable-context.org. Varias notas se apoyan sólo en AI Weekly o SecWatch, con la aclaración en «incertidumbres». Se descartaron Copilot Fusion (disponible desde octubre) y la filtración de Intel Nova Lake (de agosto); por espacio salieron A2UI 1.0, el ingreso de Anthropic al Russell 1000 y los auriculares Ear (note) de Nothing.
- Maquetación: el renderizador toma «*texto*» como cursiva, así que dos asteriscos en un mismo campo (reglas como «Bash(mv *)») se pierden. Se separaron en pasos distintos del Claude Tip; conviene tenerlo en cuenta o escapar el asterisco en `util.js`.
- Claude Tip: el cambio de «mv» en el modo de aceptar ediciones (2.1.340) se verificó en el registro de cambios oficial (code.claude.com) y en Freedom Tech; la URL oficial no se cita por la regla de tip repetido.

## Datos de respaldo — 10 de diciembre de 2026

- Edición Nº 44: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 9 según El Litoral (15:10) y Enterate Noticias (18:25), coincidentes con Diario Huarpe (TN) y TodoJujuy: Banco Nación $ 1.600 / $ 1.650, +$ 5 (+0,30%) contra la Nº 43. Clima: SMN vía Perfil (9/12 22:00) y Canal 26 para los cuatro días, viento de hoy de La Nación (SMN); Meteored daba 60% de chubascos tormentosos el domingo e Infoclima 90% de lluvia hoy a la mañana (sin atribución al SMN, no se usaron). Alerta naranja por tormentas en el centro y sur bonaerense, sin la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; las que venían de resúmenes diarios quedaron bloqueadas (anthropic.com, artificialanalysis.ai, blog.google, openai.com, TechCrunch, The Verge, Engadget de Roblox, MIT Technology Review, Harvard), y también CNBC, Benzinga, Washington Post, Washington Times, SCMP, technology.org y las notas de versión de platform.claude.com. Varias notas se apoyan en una sola fuente secundaria (AI Weekly, Particle, HDFC Sky, Daily CyberSecurity, DEV Community), con la aclaración en «incertidumbres».
- Se descartaron: el planeta enano hallado con Claude (la nota de Rubin es del 29/11; la de Koblischke no se pudo abrir), Muse Ember 1.1 y la expansión del agente de Gemini (sin fuente abrible), QuickBooks en Claude, Canva Cora, Mecka, Overland AI y Burro (fuentes bloqueadas), la compra de BILL (es del 20/11), los resultados de Adobe (sólo se encontraron los de 2025) y las restricciones de chips del NDAA (la nota abrible es del 4/12). Por espacio salieron la prueba de llamadas de Dots (OpenAI), el Xiaomi 18 (queda en la agenda) y el breve del robo de datos de International Bancshares.
- La firma Samsung–Modexus se publica como hecho nuevo: la Nº 42 sólo informó que la compra estaba por cerrarse.
- Claude Tip: el comentario al aprobar un plan (2.1.341, 9/12) se verificó en el registro de cambios oficial (code.claude.com) y en Freedom Tech; la URL oficial no se cita por la regla de tip repetido. Shift+Tab para el modo plan es comportamiento documentado.

## Datos de respaldo — 11 de diciembre de 2026

- Edición Nº 45: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del jueves 10 según El Litoral (14:55): Banco Nación $ 1.605 / $ 1.655, +$ 5 (+0,30%); venta coincidente en TodoJujuy y MinutoYA. Clima: SMN vía La Nación (10/12 19:00) para hoy, 29°/21° sin lluvias; Meteored vía Crónica para sábado a lunes (domingo 60% de lluvia, lunes 90% de tormentas). Sin alertas para la Ciudad (La Nación vía Yahoo).
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch. No se pudieron abrir BleepingComputer, NST, CNN (vía KRDO), The Hill, Splitangle (Auterion) ni Zacks (Oracle). Varias notas se apoyan en un resumen (The Neuron, DEV Community), con la aclaración en «incertidumbres».
- La falla de IIS (CVE-2026-105519) es distinta de NemesIIS (CVE-2026-142748) según Tenable y la Zero Day Initiative; no se encontró confirmación directa de que NemesIIS se ataque, como dijo la Nº 44 sobre Daily CyberSecurity. Queda para revisar; no se publica fe de erratas sin fuente que lo contradiga.
- Se descartaron: Proton Lumo Code (sin fuente abrible específica), el lanzamiento del Xiaomi 18 (no se confirmó que ocurriera el 10), Huawei Pura X Max (sólo anticipo) y Claude Duet fuera de vista previa (claude.com/changelog no se abrió). Por espacio salió del glosario «Marca de agua invisible»; «Preentrenamiento» ya se había usado el 1/12.
- Claude Tip: reanudar workflows con «p» en «/workflows» (2.1.345, 10/12), verificado en el registro de cambios oficial (code.claude.com/docs/en/changelog.md) y en Classmethod; la URL oficial no se cita por la regla de tip repetido. Según Classmethod, al 11/12 la 2.1.345 está en el canal «next».

## Datos de respaldo — 12 de diciembre de 2026

- Edición Nº 46: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del viernes 11: venta $ 1.655 según MinutoYA (19:33), Examedia/TN («valores del cierre») y TodoJujuy; compra $ 1.605 según La Nación, Voces Críticas y Diario Mendoza (sin cambios en el día). Sin variación contra la Nº 45. El lunes 14 el mercado abre a las 10. Clima: SMN vía La Nación (11/12 19:00) para hoy y El Cronista (SMN, 11/12) para domingo a martes; La Derecha Diario (SMN) daba 29° el lunes y 26°/18° el martes. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; los links de los resúmenes (claude.com, blog.dera.page, gitlab.com, TechCrunch, The Verge, CBC, the-decoder, Zawya) quedaron bloqueados. La principal de Claude Duet se apoya en 9to5Mac, TestingCatalog e iClarified; la disponibilidad en la Argentina se deduce de la política de regiones habilitadas de Anthropic (no hay lista de países de Duet). GitLab se apoya en Ecosistema Startup y The AI Gazette.
- Se descartaron: LangChain (la ronda es del 16/11), Mottu (8/12), Conduct y Exa (ya publicadas), el freno del centro de datos de US$ 45.000 millones de Anthropic (sólo un cable de WorldAttention), Gemini app plugins, SynthID, Latent Labs y la votación del NDAA (fuentes bloqueadas o sólo resúmenes). Por espacio salió el breve de Setpoint (Hg).
- Maquetación: las variables de entorno largas del Claude Tip desbordaban el recuadro. Se agregó `overflow-wrap: anywhere` a `.tip li` en `pipeline/templates/diario.css`; ahora se cortan dentro de la palabra (ojo al copiarlas del PDF).
- Claude Tip: las trazas de Claude Code por consola. OTEL_LOG_SYSTEM_PROMPTS (2.1.346) no figura en la documentación oficial, así que no se usó; el tip usa sólo variables documentadas en code.claude.com/docs/en/monitoring-usage (CLAUDE_CODE_ENABLE_TELEMETRY, CLAUDE_CODE_ENHANCED_TELEMETRY_BETA, OTEL_TRACES_EXPORTER=console, OTEL_LOG_TOOL_DETAILS). Las novedades de 2.1.346 en las trazas salen de Classmethod y daily.rclabs; el registro de cambios oficial no se pudo abrir.

## Datos de respaldo — 13 de diciembre de 2026

- Edición Nº 47: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del viernes 11 en Banco Nación ($ 1.605 / $ 1.655, variación 0,00%) según El Litoral (15:05), C5N (17:19) y Contexto Tucumán (18:02); sábado y domingo sin mercado, el lunes 14 abre a las 10. Clima: SMN vía La Nación (12/12 19:00) y Canal 26 (12/12) para hoy, 27°/20°, nublado, 10 a 40% de lluvia; El Cronista (SMN, 11/12) para lunes a miércoles. La Derecha Diario (SMN) daba 29° el lunes y 18°/26° el martes. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch; los originales de los resúmenes diarios quedaron bloqueados (openai.com de la ficha de sistema, anthropic.com, claude.com/pricing, NIST, GitHub changelog, The Hacker News y Help Net Security de HashiCorp). HCP Terraform se apoya sólo en el resumen de la Cloud Security Alliance y Nscale sólo en Dealroom, con la aclaración en «incertidumbres».
- Se descartaron por fecha: Molmo 3 (3/12), MMM-Bench de Andon Labs (5/12), el informe del WSJ sobre los ingresos de OpenAI (3-4/12), el ingreso de Anthropic al Nasdaq-100 (anunciado el 3/12; sólo va en la agenda), Covenant (7/12) y la alerta de estafas de WhatsApp (8/12). Sin fuente abrible: Google–Mercor, los envíos de Ascend de Huawei y la reconstitución completa del Nasdaq-100. Por espacio salió la caída de Microsoft 365 del 12/12.
- La cifra «42% debajo del objetivo» de ventas corporativas de OpenAI que daban los resúmenes no apareció en ninguna fuente abierta; las fuentes del 4/12 hablan de casi 20% debajo del objetivo del cuarto trimestre.
- Claude Tip: /changelog (2.1.345, 10/12), verificado en el registro de cambios oficial (code.claude.com/docs/en/changelog) y en Havoptic.

## Datos de respaldo — 14 de diciembre de 2026

- Edición Nº 48: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar: sigue valiendo el cierre del viernes 11 en Banco Nación ($ 1.605 / $ 1.655, 0,00%) según El Litoral (15:05) y Contexto Tucumán (18:02); hoy el mercado abre a las 10. Clima: SMN vía Perfil (14/12 05:30), Urgente24 (13/12) y La Nación (14/12): hoy 28°/21° con tormentas aisladas a la madrugada y la mañana, martes 28°/18°, miércoles 29°/20°. El jueves sólo hay máxima (30° según Urgente24, 32° según Perfil); el pronóstico salió con tres días porque el esquema exige mínima. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes quedaron bloqueadas (Scientific American, The Decoder, TechCrunch de OpenAI y Mercor, Tom's Hardware, The Verge, Business Insider, Guardian). Albanese, Baidu B30Z y la breve de Gemini y Apple Health se apoyan en una sola fuente.
- Se descartaron: Clef 2 de Cloudflare (sin fecha), las huellas de Blackwell en modelos chinos (informe del 12/11; sin hallazgo nuevo de Tencent o Alibaba), la caída de Meta del 11/12 (las notas eran de 2024 y 2025; se publicó como breve la del domingo 13 según Newsquawk), OpenAI y Mercor y la baja de ingresos de OpenAI (sin fuente nueva abrible), AlphaFold Kinome (10/12) y Atom Computing (8/12). Por espacio salieron la breve de Apple Health en Gemini, la del Nasdaq-100 (va dentro de la nota de Anthropic) y el término «Procesador de pagos» del glosario.
- Hora de consulta: las fuentes se abrieron entre las 06:00 y las 07:20; se registró 06:44 por el control de frescura del preflight (cierre + 1 hora).
- Claude Tip: sandbox.allowNewRepositories (2.1.346, 11/12), verificado en el registro de cambios oficial (code.claude.com/docs/en/changelog.md) y en Havoptic; la URL oficial no se cita por la regla de tip repetido. La ruta exacta dentro de settings.json se deduce del nombre de la opción.

## Datos de respaldo — 15 de diciembre de 2026

- Edición Nº 49: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar: cierre del lunes 14 en Banco Nación $ 1.605 / $ 1.655 (0,00%) según Ámbito (16:52); venta sin cambios según Diario Neuquino y NewsDigitales (19:10). Clima: SMN vía Perfil (15/12 05:30) para martes a viernes; la mínima del jueves (22°) sale de Cadena 3, porque Perfil no la daba. Sin alertas para la Ciudad (Perfil, Cadena 3, La Nación).
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch. No se pudieron abrir The Neuron, Bloomberg (entrevista de Amodei) ni CNBC (resultados de Oracle). Cloudflare (8-K), Amazon–Decart (Radio Nepal), las 600 fallas de Apple (TidBITS) y Hygon (TrendForce, previo al evento) se apoyan en una sola fuente, con la aclaración en «incertidumbres».
- Se descartaron: la falla de ARTEX y el gusano «AI Hulud» (fuera de la ventana de 48 horas), la investigación de la CMA sobre Meta y WhatsApp (9/12), el vencimiento del bloqueo de Anthropic como nota (ya publicado el 14; queda en la agenda, con la discrepancia 174 contra 303 millones de acciones anotada en la nota de Amodei) y Albanese con las empresas de IA (ya publicado). Por espacio salieron el término de glosario «Días de cobro (DSO)» y fuentes repetidas (Dealroom, Quartz, BestHub, Freedom.Tech).
- Claude Tip: «ctrl+x y» / «ctrl+x o» ante un bloqueo del modo automático (2.1.347, 14/12), verificado en el registro de cambios oficial (code.claude.com/docs/en/changelog.md), DEV Community y Tech Bytes; la URL oficial no se cita por la regla de tip repetido. La documentación de modo interactivo todavía no menciona esos atajos.

## Datos de respaldo — 16 de diciembre de 2026

- Edición Nº 50: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del martes 15 en Banco Nación: $ 1.600 / $ 1.650 (−$ 5, −0,30%) según Ámbito (16:12), MDZ (15:34) y Cholila Online (19:33); venta $ 1.650 también en MinutoYA. El Litoral (15:06) daba $ 1.605 / $ 1.655, probablemente un valor de media jornada. Clima: SMN vía Perfil/Examedia (16/12 03:36) y La Nación (16/12 02:29); el sábado, Crónica (SMN, 15/12). Hoy 30°/19°, jueves 34°/22° con tormentas a la noche (40 a 70%). Sin alertas para la Ciudad; la amarilla por tormentas es para el sudoeste bonaerense.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch no pudo abrir unite.ai (Índice Económico de Anthropic), The Hindu (empresa rusa que reclutaba con IA), CNET, Seattle Times, la nota de CNBC sobre Irregular, The Information (Fireworks) ni la nota de Trend Micro en BleepingComputer. Copilot, Irregular, Trend Micro, Vite y AI Clearing se apoyan en una sola fuente abierta.
- Se descartaron: la computadora de Gemini en Mac gratis (las fuentes abiertas dicen que sigue siendo paga), la propuesta de ley de Anthropic (es del 30/11), Nemotron 3.5 Decision (no se confirmó el lanzamiento), DEUTZ SerDia (4/12), el gusano AI Hulud (fuera de la ventana, como ayer), Halter y Mercor (sin fuente abrible), Apple Intelligence en China (ya cubierto con iOS 27.3) y la biometría por defecto de Google Play (11/12). El subsidio de intereses de Anthropic a los bonos de TeraWulf, que daba un resumen, no aparece en ninguna fuente abierta y no se publicó. Por espacio salió el término de glosario «Servidor de desarrollo».
- Claude Tip: MEMORY.md ya no se toma como instrucciones estrictas (2.1.348, 15/12), verificado en el registro de cambios oficial (code.claude.com/docs/en/changelog.md) y en la documentación de memoria (code.claude.com/docs/en/memory); se cita sólo la documentación por la regla de tip repetido.

## Datos de respaldo — 17 de diciembre de 2026

- Edición Nº 51: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del miércoles 16 en Banco Nación: $ 1.595 / $ 1.645 (−$ 5, −0,30%) según Ámbito (16:16) y Noticias Argentinas (17:34); el promedio del BCRA ($ 1.646,68) no se usó. Clima: SMN vía Perfil (17/12 00:06), Urgente24 y Crónica: hoy 34°/22° con tormentas aisladas a la noche (40 a 70%), viernes 30°/22° con chaparrones a la mañana, sábado y domingo 30°/22° sin lluvias importantes. El cielo del fin de semana no figuraba en las fuentes: se puso «parcialmente nublado» como aproximación. La Nación daba 24° de mínima hoy y 19° el viernes, sin atribución al SMN. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- No se pudieron abrir CNBC (Gemini Titanium y límites de Siri) ni Pasquale Pillitteri (voz en Claude Code). Titanium, la voz de Claude Code y la cifra de 20 pedidos de Siri se apoyan en una sola fuente abierta.
- Se descartaron: Claude para Outlook disponible para todos los planes pagos (sólo un agregador con fechas contradictorias), el agente de Gemini en más países (ya cubierto el 15), GPT-6.3 Astra en Terminal-Bench (ya publicado el 13) y Goodfire (15/12, sin fuente abierta). Por espacio, Aadhaar pasó de nota a breve y salió el término «ML-KEM» del glosario.
- Claude Tip: CLAUDE_CODE_WEB_SEARCH_MODEL (2.1.349, 16/12), verificado en el registro de cambios oficial (CHANGELOG.md del repositorio anthropics/claude-code) y en la prueba de Classmethod. La página de configuración de modelos de code.claude.com no la mencionaba en la parte que se pudo leer.

## Datos de respaldo — 18 de diciembre de 2026

- Edición Nº 52: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del jueves 17 en Banco Nación: $ 1.595 / $ 1.645 (sin cambios) según El Litoral (14:55, relevamiento de las 14:25) y la barra de mercados de El Cronista; venta de cierre $ 1.645 también en MinutoYA (20:11). El Destape daba −0,30% en una entrada de las 09:15, contra el día anterior a la apertura. Clima: SMN vía Perfil (18/12 00:41) y Ámbito (17/12 23:16): hoy 30°/21° con tormentas y chaparrones hasta el mediodía (40 a 70%), sábado 28°/22° nublado, domingo 31°/22° con baja probabilidad de lluvia. El lunes sólo tenía máxima (31°, Perfil): el pronóstico salió con tres días. La Nación y Perfil no incluyen a la Ciudad en las alertas; Ámbito mencionaba una amarilla para el AMBA sin confirmación en otras fuentes.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Se descartaron: la licencia del New York Times a Google (15/12, fuera de la ventana), la declaración de Lutnick ante el Senado (no hubo fuente con lo que dijo), las fallas de Barracuda (son de noviembre), las declaraciones juradas de ex investigadores de OpenAI y Anthropic (no aparecen en las fuentes abiertas) y lo ya publicado ayer (Titanium, Lyria 4, Iniciar sesión con Claude, la demanda de los cuatro estados, Databricks, Ramp). Por espacio salió la nota del interruptor de IA generativa de Adobe.
- Anthropic (préstamo de US$ 17.000 millones) y Departamento de Justicia (NemesIIS) se apoyan en informes de Bloomberg y Forbes que no se pudieron abrir, con la aclaración en «incertidumbres».
- Claude Tip: «/code-review --include-nits --include-pre-existing» (2.1.348, 15/12), verificado en la documentación oficial (code.claude.com/docs/en/code-review-local.md); el registro de cambios de gradually.ai no se cita por la regla de tip repetido.

## Datos de respaldo — 19 de diciembre de 2026

- Edición Nº 53: WebFetch no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del viernes 18 en Banco Nación: $ 1.600 / $ 1.650 (+$ 5, +0,30%) según Ámbito (16:07), Noticias Argentinas (16:54), Uno Entre Ríos (18:34) y El Litoral (14:55); el lunes 21 el mercado abre a las 10. Clima: SMN vía Perfil (19/12 05:30), con La Nación y La Derecha Diario: hoy 30°/22° sin lluvias, domingo 31°/22° con posibles chaparrones a la mañana, lunes 29°/23° (Perfil da 80% de lluvia; La Derecha Diario, 10 a 40% a la mañana), martes 28°/21° (La Derecha Diario: 31°/22°). Los milímetros y el viento no figuraban en las fuentes. Sin alertas para la Ciudad; la amarilla por tormentas es para la provincia.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; los enlaces tomados de resúmenes quedaron bloqueados (CNBC, NPR, BBC, unite.ai y otros). Los primeros intentos se repitieron con URLs de búsquedas.
- Se descartaron: la demora del preentrenamiento de Anthropic (anunciada el 30/11), ClickHouse (14/12), Mercor (resultados de abril), GPT-Live-1.2, Neel Nanda y Truecaller–TaskGenie (sin fuente abrible), Barracuda (ya descartada) y la falla de ServiceNow (una sola fuente agregadora). Por espacio salieron la nota de Lovable, dos fechas de la agenda y el término «Conjetura».
- Claude Tip: reglas «deny»/«ask» por parámetro de herramienta MCP (2.1.352, 17/12), según las notas de versión citadas por DEV Community y AI Agent News, y el registro de cambios oficial (code.claude.com/docs/en/changelog, no citado por la regla de tip repetido). La página de permisos oficial todavía dice que las reglas «mcp__» con paréntesis se ignoran en settings; se aclaró en el tip. gradually.ai no se citó por la regla de tip repetido.

## Datos de respaldo — 20 de diciembre de 2026

- Edición Nº 54: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar: sin mercado el fin de semana, se publica el mismo cierre del viernes 18 en Banco Nación ya verificado en la Nº 53 ($ 1.600 / $ 1.650, sin variación). Clima: SMN vía La Nación (20/12 00:00) para hoy, 30°/23°, mayormente nublado con 70% de lluvia entre la mañana y el mediodía; lunes a miércoles según La Derecha Diario (18/12, SMN) y El Cronista (chaparrones intensos el lunes a la mañana). Martes y miércoles se apoyan en una sola fuente de hace dos días. La alerta amarilla por tormentas es para la provincia; La Nación no nombra a la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes diarios quedaron bloqueadas y se buscaron de nuevo.
- Se descartaron: Monzo (ronda anunciada el 14/12), Nvidia y Jensen Huang (restitución de noviembre), los skimmers de Lowe's y jsDelivr (15 al 17/12, ya fuera de la ventana), y la nota de Perplexity for Engineering, que salió por espacio. Deere, CarMax y la breve de Etched se apoyan en una sola fuente abierta de medios (Etched, además, en el blog de OpenAI).
- Claude Tip: pestañas por repositorio en /diff (2.1.352, 17/12), según las notas de versión recopiladas por Havoptic y remio, y la página oficial del panel /diff (claude.com/changelog, 3/9).

## Datos de respaldo — 21 de diciembre de 2026

- Edición Nº 55: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar: sin mercado el fin de semana, se publica el cierre del viernes 18 en Banco Nación ya verificado en la Nº 53 ($ 1.600 / $ 1.650, sin variación); hoy el mercado abre a las 10. Clima: SMN vía Perfil (21/12 05:30), Infobae (21/12 02:22), Sumario y Cadena 3 (20/12 23:00): hoy 33°/23° con tormentas fuertes a la noche (40 a 70%), martes 31°/21° con chaparrones, miércoles 29°/23°, jueves 30°/22° sin lluvia. Perfil daba 32° de máxima hoy y 16° de mínima el miércoles (los demás, 23°). Alerta amarilla por tormentas para la Ciudad a la noche según Infobae; la naranja es para el centro y oeste de la provincia.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes quedaron bloqueadas y se buscaron de nuevo.
- Se descartaron por fecha (anteriores al sábado 19): la renuncia de Neel Nanda (18/12), la compra de Zscaler por CrowdStrike (23/11), la ronda de BVIO (15/12), Model Specializer de Google (18/12), Inworld STT-1.5 (17/12), las pruebas de Monzo con agentes (7/12), GPT-6.3 Astra y los documentos triturados (17/12), los juguetes con IA retirados y la denuncia sobre la herramienta SMART de la FAA (18/12), y las compras y rondas del 18/12 (Truecaller–TaskGenie, Wolters Kluwer–Zeno, Savitar, Crux). Por espacio salió la nota de las tarjetas de regalo de Esso y Mobil (Imperial) y el término «Consentimiento unánime» del glosario.
- La nota principal (EIM1) se apoya en Reuters, Forbes, StockAnalysis y The National; no se pudo abrir el informe de OpenAI. La de Birch y Swinnerton-Dyer, en Unite.AI, HOL y Nacionale (única que informa la verificación de Sutherland). SpannerCG, Pindrop, Acronis y Nojima se apoyan en una sola fuente abierta.
- Claude Tip: skills que traen los servidores MCP (beta desde el 24/11 según el registro de cambios de Anthropic; sin beta desde la 2.1.353, 18/12, según wmedia y Claude Updates). La regla «deny» con «Skill(mcp__servidor__*)» sale de wmedia; no se abrió la página oficial de MCP de code.claude.com.

## Datos de respaldo — 22 de diciembre de 2026

- Edición Nº 56: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del lunes 21 en Banco Nación: $ 1.605 / $ 1.655 (+$ 5, +0,30%) según Ámbito (16:08), El Destape (20:15), El Litoral (15:17) y MinutoYA (20:19). Clima: SMN vía Perfil (22/12 05:30) y La Nación (21/12 19:00): hoy 31°/23° con tormentas aisladas (10 a 40%), miércoles 30°/23°, jueves 30°/23°, viernes 29°/23°. Milímetros y viento no figuraban en las fuentes del SMN (Meteored daba 17 mm hoy, no se usó). Alerta amarilla por tormentas para la provincia con el AMBA (Perfil y Vive).
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- Se descartaron por fecha: el acuerdo de STMicroelectronics con AWS (16/12), INTELLECT-4 (18/12), Megaspeed (noviembre), Gemini Helium como lanzamiento (18/12; sólo entró la suba de Alphabet del 21), la filtración de Changi (10/12), la falla de Windows KB5135566 y la caída de Microsoft 365 (17 y 18/12), y la plenaria de la WAICO (19/12). Powerfleet y Bitdeer no se pudieron confirmar con fecha. The Hill, US News, CNBC, StockTitan y fourweekmba no se pudieron abrir.
- AST SpaceMobile, Desert Ant Labs, Partex.AI–Altibbi, Gausium–Tesco, Firefox 162.0.2 y la nota de física de GPT-Ada se apoyan en una sola fuente abierta. La vuelta de la nave de Starship (vuelo 16) es posterior al cierre.
- Claude Tip: atajo Shift+Flecha arriba/abajo para cambiar el esfuerzo (2.1.354, 21/12), verificado en la documentación oficial (code.claude.com/docs/en/interactive-mode) y en Classmethod.

## Datos de respaldo — 23 de diciembre de 2026

- Edición Nº 57: WebFetch otra vez no pudo leer DolarApi, las dos URLs de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 22 en Banco Nación: $ 1.605 / $ 1.655 (sin cambios) según El Litoral (15:11), Noticias Argentinas (16:56), FM Luzu (17:42) y MinutoYA (sólo venta). Clima: SMN vía La Nación (23/12 02:00) para hoy, 30°/23° con chaparrones a la mañana (10 a 40%); jueves a sábado según La Derecha Diario (22/12, SMN): 30°/23°, 29°/23° y 30°/18°, sin lluvias importantes. Urgente24 y El Cronista (20/12) daban mínimas 1 a 3 grados más bajas. Milímetros y viento no figuraban. Alerta amarilla por tormentas para la Ciudad hoy (SMN vía La Nación).
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; no se pudieron abrir las páginas de Anthropic (pausa de Model 8, índice de automatización, OSS Scanner), OpenAI (casos de seguridad), Moonshot, BleepingComputer ni CNBC. Esas notas se apoyan en medios secundarios.
- Se descartaron: Dirty Wrap (17-18/12, fuera de la ventana), Muse Network de Meta y la demanda por Muse (la breve salió por espacio), Pickle, Sony–Tamron, AT&T–FCC y los márgenes negativos de Perplexity y Harvey (sin fuente abrible). Por espacio salió el término de glosario «Principal de servicio».
- Claude Tip: cursor de teclado en pantalla completa (Shift+Flecha izquierda y Ctrl+], 2.1.348), verificado en la documentación oficial de atajos (code.claude.com/docs/en/keybindings); visto en el repaso semanal de Releasebot. Se aclara el choque con el atajo de artifacts.

## Datos de respaldo — 24 de diciembre de 2026

- Edición Nº 58: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del miércoles 23 en Banco Nación: $ 1.605 / $ 1.655 (sin cambios) según El Litoral (14:51), Opinando San Nicolás (19:24) y MinutoYA (20:16, sólo venta). Hoy 24 los bancos abren; el viernes 25 no hay mercado. Clima: SMN vía Perfil e Infobae (24/12 00:01) y Bloomberg Línea (23/12): hoy 30°/24° con chaparrones a la mañana (40 a 70%; Infobae no los menciona) y Nochebuena seca, viernes 28°/23° con tormentas aisladas a la tarde (10 a 40%), sábado 30°/18°, domingo 29°/20°. Milímetros no figuraban; el viento máximo (22 km/h) sale de Perfil y Bloomberg. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes quedaron bloqueadas (The Washington Post, TechCrunch, Bloomberg, Reuters, CNBC, la página de CISA) y se buscaron de nuevo.
- La nota principal se apoya en la carta original de la SEC (EDGAR, 6/11) más MLQ.ai, Chip Dispatch y AI Weekly; el artículo del Post no se pudo abrir.
- Se descartaron: el agente de seguridad de DeepMind y la declaración de la IACR (21/12, fuera de la ventana), GLM-5.4 (noviembre), Lucidean (10/12), Elephantech y Megaspeed (sin fuente nueva abrible), la extensión de la tregua con China a julio de 2027 y el SPAC de EigenQ (sin confirmar), Apple iOS 27.3.1 (ya publicada el 22) y Trellix HX (avisos del 14 al 17/12). Por espacio salieron la nota de Cloudflare (3.000% más de pedidos de ayuda; blog leído en parte) y el término de glosario «SSRF»; Movable Type/CatDV pasó a breve.
- SK Hynix, Figure y Movable Type/CatDV se apoyan en una sola fuente abierta. En Movable Type las fuentes no coinciden en el número de CVE de la falla de 9,3 del asistente; no se publicó.
- Claude Tip: mensajes entre proyectos (beta del 22/12 en Pro, Max y Ultra), verificado en el registro de cambios oficial (claude.com/changelog) y en The Next Web. El texto exacto del pedido es un ejemplo, no una fórmula documentada.

## Datos de respaldo — 25 de diciembre de 2026

- Edición Nº 59: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del jueves 24 en Banco Nación (rueda corta, cambios hasta las 12): $ 1.605 / $ 1.655 (sin cambios) según La Noticia 1 (15:28) e Informate Salta (14:30, cotización de las 12:01); Río Negro (Rava, 10:45) daba 0,0%. Hoy no hay mercado; vuelve el lunes 28. Clima: SMN vía Perfil (25/12 05:00) y La Nación (25/12 00:10), con Infobae y MDZ (24/12): hoy 28°/22° con tormentas aisladas desde la tarde (hasta 40%) y ráfagas de 50 km/h al rotar el viento; sábado 29°/19°, domingo 27°/17° y lunes 28°/18° según Perfil (Meteored), sin lluvia. Milímetros no figuraban. Sin alertas para la Ciudad; amarilla por tormentas en el norte de la provincia.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes quedaron bloqueadas (TechCrunch salvo Cloudflare, The Verge, The Next Web, CNBC, Reuters, Engadget, el blog de Microsoft, GitHub) y se buscaron de nuevo.
- Se descartaron por fecha (anteriores al miércoles 23): la investigación de Italia a Google y Microsoft (21/12), la declaración de desastre de Kansas (21-22/12), el «ya veremos» de Trump sobre la ley de chips (22/12), Akamai Guardicore (20/12), Megaspeed (21/12), MetLife (15/12) y la falla de Samba/SMB (11/12). Entrepreneur contra Meta no se repitió (ya salió el 24). Sin fuente abrible: la vuelta de EIM-1 a pruebas, el reclamo de investigadores en The Washington Post, Agensh 1.5 y Pangram 4.2. Por espacio salió el término de glosario «Topología cuántica».
- La nota principal se apoya en Unite.AI, AI Weekly y Arageek; no se pudo abrir el posteo de Altman ni TechCrunch. Microsoft (atacantes con agentes), OpenAI (cómputo) y el sonido en ChatGPT se apoyan en medios que resumen la fuente original. Renesas–Atom, Memor y Google Mensajes tienen una sola fuente abierta.
- Claude Tip: /doctor prompt-audit revisa la memoria guardada y marca reglas de estilo dañinas (2.1.354, 22/12) según ClaudeHub y Classmethod; el comando está en la documentación oficial (code.claude.com/docs/en/memory, desde 2.1.283). Classmethod no se citó por la regla de tip repetido (su URL ya se usó el 22/12).

## Datos de respaldo — 26 de diciembre de 2026

- Edición Nº 60: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar: hoy cuenta otra vez el cierre del jueves 24 (el viernes 25 fue feriado), $ 1.605 / $ 1.655 (sin cambios) en Banco Nación según Ámbito (24/12 18:21) y Los Andes (24/12 19:07); Río Negro confirma la venta y que el mercado vuelve el lunes 28. Mayorista: $ 1.629 a $ 1.630. Clima: SMN vía Perfil (26/12 00:12) y La Derecha Diario (25/12): hoy 30°/18° con 0 a 10% de lluvia en la madrugada y ráfagas de hasta 50 km/h a la mañana, domingo 27°/17°, lunes 30°/20°, martes 32°/22°. Cadena 3 daba cifras distintas y una alerta por tormentas que ninguna otra fuente repetía; no se usó. Milímetros no figuraban. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de los resúmenes diarios quedaron bloqueadas (OpenAI, The Verge, TNW, SCMP salvo Reuters, Tom's Hardware, Tech in Asia, NBC) y se buscaron de nuevo.
- Por los feriados de Navidad se aceptaron dos hechos del miércoles 23 a la noche que se difundieron el 24: el informe de OpenAI sobre EIM-1 (vuelta al uso interno y el empleado que quitó los controles) y el informe de Thinking Machines sobre búsqueda de recompensa. La nota principal (estudio de Science sobre consejos médicos, 24/12) sí está dentro de la ventana.
- Se descartaron por fecha: la fusión de Cohere con Aleph Alpha (23/12, mediodía), la carta de fin de año de Jensen Huang (21-22/12), la cláusula de BBVA sobre agentes de IA (21-22/12), el proyecto de ley de Texas SB 594 (presentado el 18, difundido el 22), el ingreso de Nvidia y SpaceXSI al Frontier Model Forum (21/12), el benchmark MultiVerse de DeepMind (principios de diciembre) y las funciones de IA pagas de Bloc de notas y Paint (22/12). La postergación de la salida a bolsa de SB Energy es de septiembre. No se encontró fuente abrible para el ataque a la aduana de Corea del Sur ni para la clave filtrada de Adoptium. Por espacio salieron la nota de JFrog sobre 40 repositorios de Hugging Face, la breve de los bancos de Bangladesh y el término de glosario «Acción colectiva de valores».
- La demanda colectiva contra Cerebras se habría presentado el martes 22; se conoció por los avisos de estudios de abogados del 23 y 24. Nintendo–PUX, Sarvam, NHG Health y Tencent Hy4.1 Flash se apoyan en el comunicado o en fuentes que coinciden; Thinking Machines, en su propio blog más AI.info.
- Claude Tip: servidores MCP de Things 3.26 (22/12) conectados como conector personalizado, según MacRumors, 9to5Mac y TechCrunch; los pasos del conector se verificaron en el centro de ayuda de Claude (support.claude.com, artículo 11175166). No se pudo abrir la guía de Cultured Code: el tip remite a ella para activar la conexión en Things, sin nombrar menús.

## Datos de respaldo — 27 de diciembre de 2026

- Edición Nº 61: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del jueves 24 en Banco Nación, $ 1.605 / $ 1.655 (sin cambios), según Ámbito (24/12 18:21); mayorista $ 1.629. El mercado vuelve el lunes 28. Clima: hoy 27°/18°, despejado y sin lluvia, viento del este de hasta 22 km/h a la noche (SMN vía La Nación, 27/12 02:00, y Yahoo/La Nación); lunes 30°/20° (Perfil, 26/12) con temperaturas en alza (Canal 26); martes 34° (SMN vía Canal 26; Perfil daba 33 a 35) con mínima de 22 (Perfil, 26/12); miércoles 24°/16° con lluvias moderadas según Cadena 3, la única fuente con cifras para ese día. Cadena 3 daba 26° para el martes, que no coincide con las demás, así que los números del miércoles son los menos firmes. Perfil anuncia un frente frío con tormentas el miércoles a la tarde y noche. Milímetros no figuraban. Sin alertas para la Ciudad; la amarilla por tormentas es para el NOA, el NEA y la Patagonia.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas directamente en resultados de WebSearch; las tomadas de resúmenes quedaron bloqueadas (The Next Web salvo Corea, The Decoder, Unite.AI, Wired, BleepingComputer, Tom's Hardware, Engadget, IEEE Spectrum, Towards Data Science) y se buscaron de nuevo.
- La nota principal (FaceStealer) se apoya en AI Weekly, que resume la investigación del Wall Street Journal del 25/12, y en el titular de The Next Web recogido por AI eNews; no se pudo abrir ninguno de los dos originales. China–datos, HappyShrimp 2.0, Nvidia en el año, los fundadores de la informática india (IANS) y las rondas de AlleyWatch se apoyan en una sola fuente abierta.
- Por la demora de los feriados se aceptaron la actualización de Mistral Vibe (24/12 a mediodía) y la firma de la ley de centros de datos de Nueva York (24/12 a la mañana).
- Se descartaron por fecha: la fusión SpaceX–Tesla (cancelada el 7/12), el quinto fab de TSMC en Arizona (4/12), Dory 2.0 de Nvidia (22/12), Osmo Film Set MCP (21/12), Mythic (9/12), los Gems de Gemini convertidos en skills (septiembre), Neutrino-2, las declaraciones de Reid Hoffman (7/12) y Saved Logins de Claude (18/12, sólo en Estados Unidos). Sin fuente confiable con fecha: el plan «Project OT» de Meta (la nota de Khaama mezcla hechos de mayo, julio y agosto) y el recuento de «pace-quitting» (el resumen en español tenía datos contradictorios). Por espacio, HappyShrimp 2.0 pasó a breve y salió el término de glosario «Índice equiponderado».
- Claude Tip: skill propia para armar dashboards, a partir de la comparación con y sin skill publicada por OWOX (18/12); los pasos para crear y subir una skill se verificaron en el centro de ayuda de Claude (support.claude.com, artículo 12512198), que nombra el archivo «skill.md» y pide la ejecución de código encendida. No se pudo abrir la nota de Towards Data Science del 26/12 sobre el mismo tema.

## Datos de respaldo — 28 de diciembre de 2026

- Edición Nº 62: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar: sigue valiendo el cierre del jueves 24 en Banco Nación, $ 1.605 / $ 1.655 (sin cambios), según Ámbito (24/12 18:21); el mercado vuelve hoy lunes 28 a las 10, después del cierre. Clima: hoy 30°/19°, algo nublado, sin lluvia, viento norte de 13 a 22 km/h (SMN vía La Nación, 28/12 02:00; Cadena 3 daba 30°/20°, Meteored 29°/19°); martes a jueves según Meteored: 31°/21° soleado, 28°/18° con lluvia débil (70%, 1 mm) y viento fuerte del sur de hasta 64 km/h, 26°/15° soleado. Cadena 3 daba para esos días 28°/23°, 25°/17° y 25°/18°: las cifras de martes a jueves son poco firmes. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch y páginas de AI.info, explainx y AI Weekly; quedaron bloqueadas The Decoder, Nikkei, SCMP, Tom's Hardware, Bloomberg, FT, NBC, CNBC, BleepingComputer, TechCrunch (salvo Gemini), DataBreaches.net, el blog de DeepMind y code.claude.com/docs/en/memory.
- Se descartaron por fecha: Grok 4.8 (post del 24), MiniMax M4 y el chip de 55 nm (24/12), Tencent HY-World 3 (22-23/12), el «poisonless poisoning» de LessWrong (20/12), Model 7 de Anthropic (mediados de diciembre), el robo a Coinbase (25/12) y la nota de opinión de Asia Times sobre la prohibición de Claude en China. Sin confirmación: el módulo «Umber Finch» de Claude Desktop (AI Weekly dice que Anthropic lo admitió; explainx, que no respondió) y la «licencia No Claude» (SCMP no se pudo abrir). Por espacio salieron la nota del tribunal de Guangzhou, la de Moore Threads Lushan, las breves de DeepSeek y H2Corporation y el término «Memoria HBM».
- Chip Dispatch atribuye el cambio de Trump sobre la ley de chips a un motivo que ninguna otra fuente repite; no se publicó. AP da el 1 de enero como entrada en vigor; Chip Dispatch, el 2.
- Claude Tip: «sandbox.filesystem.ask» (2.1.354) según AI Parabellum; la referencia oficial de configuración (code.claude.com/docs/en/settings-reference.md) lo lista como «List paths to approve before sandboxed commands use them». No se publicaron los atajos ctrl+x o / ctrl+x d que da el blog porque no figuran en la parte leída de la documentación.

## Datos de respaldo — 29 de diciembre de 2026

- Edición Nº 63: WebFetch otra vez no pudo leer DolarApi, la primera URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway no se intentó porque el bloqueo es de permisos, no de caché. Dólar de cierre del lunes 28 en Banco Nación: $ 1.605 / $ 1.655 (sin cambios) según Ámbito (16:18) y El Cronista (18:50), coincidente con MinutoYA y El Destape; mayorista con cifras distintas (Ámbito $ 1.630, El Cronista $ 1.651,70), no publicado. Clima: hoy 32°/22° algo nublado, 10% de lluvia a la noche, viento NO de 13 a 22 km/h (SMN vía La Nación); miércoles 25°/20° con tormentas según La Nación (29/12 00:01), con ráfagas de 51 a 59 km/h y 40 a 70% en la madrugada según Urgente24 (Crónica y A24, del 26 y 27, daban 28°/22° y 0 a 10%: el miércoles es el día menos firme); jueves 26°/13° con ráfagas de 42 a 50 km/h a la mañana y viernes 28°/16° según Crónica y A24 (Urgente24 da mínima de 18). Milímetros no figuraban. Sin alertas para la Ciudad; amarilla por tormentas en la provincia de Buenos Aires.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch abrió los resúmenes de AI Daily (rclabs), AI Affairs, Rio Rundown y varios medios aparecidos en búsquedas; quedaron bloqueados SearchEngineJournal, CyberInsider, Search Engine Roundtable, The Hacker News, Huntress, BleepingComputer, el soporte de Apple e IBM, CISA, The Next Web, Mashable y Towards Data Science.
- La nota principal (módulo «Umber Finch» de Claude Desktop) se apoya en Interesting Engineering, SC Media y Investing.com vía Yahoo; no se abrió la página de ayuda de Anthropic. Varias notas (Bedrock, DeepMind, preprints, Venice AI, semáforos de Montreal, PlayStation, Amazon Health) tienen una sola fuente abierta, un resumen de agregador.
- Se descartaron por repetidas o fuera de ventana: Megaspeed (ya salió el 26), Coinbase (25/12), Mynaportal de Japón (25/12), SK Hynix HBM4E, ley de chips, Gemini y Mistral (salieron el 28), y las megarrondas de S&P (publicadas el 26-27 antes de la ventana; se usaron sólo como contexto). Sin fuente propia: el proyecto chino de «81 artículos» y las quejas por Opus 5.6. Por espacio salieron la breve de Cyient, la de Cashtab y el término de glosario «Frase semilla».
- Claude Tip: tope de turnos para /goal, verificado en la documentación oficial (code.claude.com/docs/en/goal.md), que fija el límite de la condición en 4.000 caracteres; Wmedia habla de 8.000 desde la 2.1.354 y no se publicó la cifra. AI Parabellum no se citó porque su URL se usó ayer.

## Datos de respaldo — 30 de diciembre de 2026

- Edición Nº 64: WebFetch otra vez no pudo leer DolarApi, las dos URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del martes 29 en Banco Nación: $ 1.605 / $ 1.655 (sin cambios) según El Litoral, BAE Negocios y Blog del Contador; mayorista $ 1.629 (BAE y Blog del Contador). Mañana jueves 31 no hay mercado. Clima: SMN vía El Cronista (29/12 22:54), La Nación (29/12 19:00) y MDZ (29/12 08:02): hoy 24°/18° con tormentas a la madrugada y a la mañana (40 a 70%), viento sur de 23 a 31 km/h y ráfagas de 60 a 69 km/h a la tarde; jueves 27°/13° (MDZ da 26°; Radio Nacional 24-25°/11-13° para el AMBA); viernes 30°/17° y sábado 31°/21° sólo según MDZ. Milímetros no figuraban. Sin alertas para la Ciudad. La hora de corte del clima es la de publicación de El Cronista; un primer intento con artículos del 27 y 28 se descartó por viejo.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch y páginas de AI Weekly; quedaron bloqueadas The Next Web (salvo Proofpoint), The Decoder, The Guardian, Engadget, CNBC, Unite.AI (salvo IndraMind), Tom's Hardware, SCMP, arXiv y Bloomberg.
- La nota principal se apoya en el blog oficial de Google, CBS News y CryptoSlate; no se leyó el 8-K. Las declaraciones de investigadores, Codex, DeepSeek–Ascend, LLaDA, LiteLLM y Moritz se apoyan en un solo resumen (AI Weekly o The CODEW).
- Se descartaron: la audiencia con CEOs de IA en febrero (Pallone lo anunció el 16/12, sin fecha ni testigos confirmados), Physical Intelligence (16/12), las inversiones de Nvidia (23/12), Tipsy Chat, AWS, Moore Threads S180, MiniMax y Langlands (sin fuente abrible). Por espacio salieron AdalFlow (ataque del 24), las breves de Liberty Global–Wyre y de las cotizaciones de ciberseguridad y el término «Clave virtual». Empresas quedó con 5 notas y Tecnología con 4.
- Claude Tip: /diff con una pestaña por repositorio, verificado en el registro de cambios oficial (claude.com/changelog, repaso del 14 al 18/12). Los atajos Shift+Arriba/Abajo para el esfuerzo y Ctrl+X D no se publicaron porque no se pudo abrir la documentación de code.claude.com.

## Datos de respaldo — 31 de diciembre de 2026

- Edición Nº 65: WebFetch otra vez no pudo leer DolarApi ni la primera URL de MET Norway (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway y el SMN no se intentaron porque el bloqueo es de permisos, no de caché. Dólar de cierre del miércoles 30 en Banco Nación, última rueda de 2026: $ 1.605 / $ 1.655 (sin cambios), según El Litoral (30/12 15:05), MinutoYA y Qué Pasa Salta; sin mayorista publicado. Hoy y el 1 de enero no hay mercado. Clima: SMN vía Infobae (31/12 02:30): hoy 27°/14°, despejado, 0% de lluvia, ráfagas de 42 a 50 km/h a la medianoche; viernes 30°/20°, sábado 30°/21° y domingo 30°/22°, sin lluvia. Big Bang News daba 15° de mínima para hoy. Milímetros y viento sostenido no figuraban. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch sólo abrió URLs aparecidas en resultados de WebSearch y páginas de AI Affairs, JournalArta, GlobeNewswire, ATLABYTE y Cloud Security Alliance; quedaron bloqueadas The Decoder, The Next Web, Bloomberg, NYT, Fast Company, BBC, The Guardian, CNBC, MarkTechPost, Calcalist, Pluto Security, VulnCheck, el blog de Apache y Tom's Hardware.
- La nota principal (SpaceX–Claude) se apoya en Electrek, DailyAI, Yahoo Finanzas y el resumen de Reuters en MarketScreener; no se leyó el artículo del Times. Reuters difiere sobre quién cortó el acceso y sobre el cierre de proyectos. Ramp, Moore Threads, Oracle, CCC, Manifold, Wolters Kluwer, Liberty Global–Wyre y UI-TARS se apoyan en una sola fuente abierta.
- Se descartaron por fecha: la retención de 30 días de Opus 5.6 (registro de cambios del 21/12), la nota de xAI y Claude de The Information (junio), Popup Maker (14/12), Cisco–Crimson Ray (10/12), el plan coreano de IA de frontera (septiembre-octubre), la advertencia de Apple por la memoria (noviembre) y el plan de ciberseguridad de Lecornu (abril). Ya publicados: el robo de código de Gemini, las salvaguardas criptográficas de Gemini, Umber Finch, Robbyant, Muse Glimmer y el FT sobre OpenAI. Sin fuente abrible: Suleyman, AMD–OpenAI (160 millones de acciones), Translated–TAUS y el traslado de Mythos a AMD. Por espacio salió la nota de la CISA sobre siete fallas explotadas; Tecnología quedó con 4 notas e IA con 5.
- Claude Tip: envío de archivos locales a conectores (2.1.354), verificado en el registro de cambios oficial de Claude Code (code.claude.com/docs/en/changelog.md). No se nombra ningún conector puntual porque la documentación no lista cuáles lo admiten.

## Datos de respaldo — 1 de enero de 2027

- Edición Nº 66: WebFetch otra vez no pudo leer DolarApi, las dos URL de MET Norway ni el SMN (permiso no concedido a tiempo en la corrida programada). Dólar de cierre del miércoles 30 en Banco Nación, última rueda de 2026: $ 1.605 / $ 1.655 (sin cambios), según C5N y Ámbito (30/12 10:34), venta confirmada por La Gaceta (30/12 18:28); mayorista $ 1.630 (C5N y La Gaceta), no publicado. El mercado reabre el lunes 4. Clima: SMN vía BAE Negocios (31/12 11:21), Infobae (31/12 00:01), Crónica (30/12 17:43) y Derecha Diario (31/12 14:52): hoy 30°/20° algo nublado, 0%, ráfagas de hasta 50 km/h a la noche; sábado 31°/21°; domingo 31°/22° con ráfagas de 42 a 50 km/h; lunes 31°/23° mayormente nublado (sólo Crónica y Derecha Diario). Tiempo3 daba 29°/16° hoy y algo de lluvia el domingo; no se usó. Milímetros y viento sostenido no figuraban. Sin alertas. Corte del clima = hora de consulta, como pide el procedimiento para el respaldo.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch abrió AI.info, Al Jazeera, The Korea Times, Korea JoongAng Daily, ABC7, MoparInsiders, Sharecafe, Retail Gazette, The Quantum Insider y varios resúmenes; quedaron bloqueados Simon Willison, The Verge, TechCrunch, Hall Attorneys, Mastra, Xiaomi, Hugging Face, la FAA, EQS, parsers.vc y code.claude.com.
- La nota principal (demanda colectiva por Umber Finch) se apoya sólo en AI.info, que cita la demanda y el centro de ayuda de Anthropic. Todas las notas de IA y Tecnología salvo Woolworths, y FAA e IONOS en Empresas, tienen una sola fuente abierta.
- Se descartaron por falta de fuente abrible: Grok 5 y River-1-Base (sólo resúmenes y Hacker News), el envío de diffs de ChatGPT Desktop (Mooth), la baliza de Sift en Claude, las pruebas de la hipótesis de Riemann, la suite de documentos de Claude (The Verge), Elephantech, Straive, Unmannd y la lista de proyectos fallidos de TechCrunch. Por espacio salió LG Onspire; Tecnología quedó con 4 notas e IA con 5.
- Claude Tip: aviso de MEMORY.md sobre el límite de 200 líneas o 25 KB en el arranque y en /status (2.1.354), verificado en dos copias del registro de cambios (AgentsRoom y Vi.ki); no se pudo abrir el registro oficial de code.claude.com.

## Datos de respaldo — 2 de enero de 2027

- Edición Nº 67: WebFetch otra vez no pudo leer DolarApi ni la primera URL de MET Norway (permiso no concedido a tiempo en la corrida programada); la segunda URL de MET Norway y el SMN no se intentaron porque el bloqueo es de permisos, no de caché. Dólar de cierre del miércoles 30 en Banco Nación, última rueda de 2026: $ 1.605 / $ 1.655 (sin cambios), según C5N (30/12), venta confirmada por La Gaceta (30/12 18:28); mayorista $ 1.630, no publicado. Hoy es sábado; el mercado reabre el lunes 4. Clima: SMN vía Perfil (02/01 05:30), NegociosAR (01/01 14:53) y A24 (01/01): sábado 31°/21° algo nublado, sin lluvia; domingo 31°/23°; lunes 31°/23° con 0 a 10% a la tarde y noche; martes 30°/23° con sol y algunas nubes. Ráfagas del este de hasta 40 km/h el sábado a la tarde según Meteored (31/12); Canal 26 (SMN, 31/12 23:05) coincide en 31°/21°. Milímetros y viento sostenido no figuraban. Sin alertas para la Ciudad.
- El cambio de temas del 25/11 ya estaba en el repositorio; no hubo que aplicarlo.
- WebFetch abrió AI.info, RIO Rundown, KillTheAI, The World of AI (algunas páginas), AI Universe Journal, ByteBrief, The Next Web, StockAnalysis, Crypto Briefing, Daily Security Review, Wiley, Wccftech, Shanghai Metals Market, Tech Times, News Minimalist, World Today News, Swissinfo, Dutch IT Channel, Perfil, NegociosAR, A24, Meteored, Canal 26 y el registro de cambios de claude.com; quedaron bloqueados River.ai, Mooth, TechCrunch, Scientific American, BleepingComputer, The Record, Newsweek, el aviso de LibreChat en GitHub, MIT News, shattered.io, FourWeekMBA y varias páginas de The World of AI.
- La nota principal (lista de algoritmos a reemplazar de NSA, CISA, NIST y otros) se apoya en The Next Web, Daily Security Review y StockAnalysis; no se abrió la declaración en el sitio de CISA. La fecha de Chrome (15/3) viene de Crypto Briefing (4/12). Grok 5, Kimi, SinhalaSafe, Baseten, Xcel, Broadcom–Vanta, despidos de enero, balance 2026, donaciones de empleados de Anthropic, Hyperscale Data, Lituania, Virginia y Vail se apoyan en una sola fuente abierta, casi siempre un resumen.
- Se descartaron: River-1-Base, el envío de diffs de ChatGPT Desktop, la matemática de los agentes de OpenAI y los ataques fallidos a Anthropic (fuentes bloqueadas); CoreWeave fuera del Nasdaq-100 (anunciado el 12/12); el récord de inversión en startups de 2026 y la escasez de HBM (sin fuente abrible o fuera de ventana). Por espacio salieron Spacetimer de Meta, el sitio de impuestos de Francia y el término «Hiperescalador».
- Claude Tip: el asesor experimental de Claude Code se apaga el 5 de enero, verificado en el registro de cambios oficial (claude.com/changelog, 21/12), que confirma la variable de entorno para reactivarlo sin nombrarla; el nombre CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR y la versión 2.1.353 salen de dos posts de la comunidad (Tech Frontline en DEV y Justin McKelvey). No se abrió code.claude.com/docs/en/advisor.
