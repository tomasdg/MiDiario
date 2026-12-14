# Procedimiento del resumen semanal (NotebookLM y Spotify)

Lo ejecutan dos tareas programadas los domingos, sin nadie mirando. No se piden confirmaciones.

- **"De Villa Urquiza al Mundo · Semanal"** (en la nube, temprano, después de la edición diaria): pasos 1 a 4 y el resumen del paso 6. Arma el material de la semana, la imagen del episodio y la página. No usa navegador.
- **"De Villa Urquiza al Mundo · Podcast"** (en la computadora de Tom, a las 9, cuando la computadora está prendida y la app de escritorio de Claude abierta): paso 5 y su resumen. Genera el audio en NotebookLM y publica el episodio en Spotify.

NotebookLM y Spotify for Creators no tienen conector ni API pública: el paso 5 se hace con el navegador de la computadora de Tom, con sus sesiones ya iniciadas. Tom pidió el 07/12/2026 no hacerlo más a mano y que se publique sin pedirle confirmación; el 14/12/2026 pidió separarlo en la tarea de las 9 y sumar la imagen del episodio.

## 1. Preparar

1. Fecha de hoy con la herramienta de hora (America/Argentina/Buenos_Aires). FECHA = AAAA-MM-DD.
2. Clonar o actualizar el repositorio (`git clone --depth 30 https://github.com/tomasdg/midiario`, o `git pull origin main`).
3. Si la edición diaria de hoy todavía no está en `ediciones/$FECHA`, seguir igual con las que haya (el resumen toma los últimos 7 días).
4. Leer las ediciones de la semana: `ediciones/*/contenido.json` de FECHA y los 6 días anteriores. Mirar también `semanal/` de la semana pasada para no repetir el enfoque ni el título.

## 2. Escribir `semanal/$FECHA/editorial.json`

```json
{
  "titulo_semana": "una oración que resuma la semana",
  "claves": [{ "titulo": "3 a 5 palabras", "texto": "una o dos oraciones con el dato concreto" }],
  "enfoque_notebooklm": "instrucciones para personalizar el resumen en NotebookLM",
  "spotify": { "titular": "", "descripcion": "" },
  "excluir": [],
  "secciones": {}
}
```

- **claves**: las 5 historias más importantes de la semana, de todas las secciones, con su cifra principal. Sólo datos que estén en las ediciones.
- **enfoque_notebooklm**: partir del de la semana anterior y ajustarlo a esta. Siempre: español rioplatense, público argentino interesado en tecnología, 10 a 15 minutos, después de la intro de bienvenida seguir con las claves, profundizar en 2 o 3 historias con lo que le importa a alguien en Argentina, cerrar con los Claude Tips, citar fuentes, aclarar cuando una cifra es de la propia empresa, no inventar.
- **spotify.titular**: el nombre del episodio, que va después de "Ep. N · ". Una frase corta y atractiva, de 4 a 8 palabras, que cuente la historia más fuerte de la semana o la idea que la une, al estilo de un titular de diario. Ejemplo del lector: "Las urnas le pegaron a la IA". Sin el número, sin "Semana tech", sin signos de exclamación ni mayúsculas sostenidas, y sin prometer más de lo que el episodio cuenta. No repetir el titular de semanas anteriores (`semanal/*/editorial.json`).
- **spotify.descripcion**: dos oraciones que digan qué semana cubre y para quién es. El script agrega la lista de temas, las fuentes y la aclaración de que se hizo con IA.
- **excluir** (opcional): lista de `id` de notas a dejar afuera de la fuente: breves de agenda que ya quedaron superados por la nota con el resultado («X presenta hoy») o anticipos de algo que la semana después contó completo.
- **secciones** (opcional): `{ "id": "seccion" }` para corregir la sección de una nota, sobre todo de las principales, cuya sección se adivina por palabras (p. ej. una falla de seguridad que cae en IA y va en `tecnologia`).

**Intro fija (pedido de Tom, 14/12/2026).** Todo episodio abre con la misma frase, «Bienvenidos a esta <N-ésima> edición de Villa Urquiza al Mundo: …» (por ejemplo, «quinta» para el Ep. 5); sólo cambia lo que va después de los dos puntos, una o dos frases que presentan la semana. Nunca arranca de golpe con una noticia. No se escribe en `enfoque_notebooklm`: `semanal.js` antepone esa instrucción, con el ordinal en palabras, y guarda el texto final en `semanal/$FECHA/enfoque-notebooklm.txt`; también la anota al principio de la fuente. En `enfoque_notebooklm` no pedir que el episodio «arranque» o «abra» con otra cosa: las claves van después de la intro.

**Número de episodio.** No se escribe: lo calcula `semanal.js` a partir de la fecha con `entrega.podcast.referencia` de `config/edicion.json` (Ep. 4 = domingo 06/12/2026, episodio doble; uno más por semana, así que 13/12/2026 = Ep. 5). Así no depende de que las semanas anteriores se hayan guardado. Si se arma a mano otro día, toma el número del domingo anterior.

**Episodio doble** (opcional): `"dias": 14` en `editorial.json` hace que la fuente cubra 14 días en vez de 7. Se usa sólo si el lector lo pide.

## 3. Generar y revisar

```
node pipeline/src/semanal.js $FECHA
```

Leer `semanal/$FECHA/fuente-notebooklm.md` completo: que no falten las principales de cada día, que no haya notas repetidas y que las claves coincidan con lo que dicen las notas.

**Carátula del episodio.** Es siempre la ilustración del podcast (la ciudad con el globo, «Panorama de IA») con el número en el círculo naranja «EPISODIO N», igual que en los Ep. 1 a 4. Nunca una carátula de solo texto. Con `spotify.json` ya escrito:

```
node pipeline/src/portada-episodio.js $FECHA
```

Toma la ilustración sin número (`pipeline/assets/podcast/caratula-base.png`, sacada de la carátula del Ep. 4) y escribe el número en el círculo naranja con la misma tipografía (Montserrat ExtraBold, incluida en esa carpeta). Genera `semanal/$FECHA/portada-ep<N>.png`, de 1024 × 1024 como las anteriores. Mirarla con Read: que el número se lea bien dentro del círculo. Si el script avisa que falta la ilustración base, no inventar otra carátula: seguir sin imagen y decirlo en el resumen.

## 4. Guardar y publicar

```
git add semanal/$FECHA pipeline
git commit -m "Resumen semanal del $FECHA"
git push origin main
```

El commit incluye la imagen del episodio. Publicar `semanal/$FECHA/web/index.html` con la herramienta Artifact usando `url` = `entrega.artifact_semanal_url` de `config/edicion.json`, para reemplazar siempre la misma página. Descripción: "Resumen de la semana del <rango>".

## 5. Podcast en NotebookLM y episodio en Spotify

Lo hace la tarea de las 9 en la computadora de Tom. La tarea de la nube no lo intenta: termina en el paso 4 y avisa que el audio se publica a las 9.

Antes de empezar: clonar o actualizar el repositorio (paso 1.2). Si a un episodio pendiente le falta `portada-ep<N>.png`, generarla con `node pipeline/src/portada-episodio.js <fecha>` y subirla con el commit del final.

**Qué episodios hacer.** Todo domingo `semanal/<fecha>/` que tenga `spotify.json` y no tenga `publicado.json` ni `fusionado.json` está pendiente, empezando por el más viejo. El primero es el episodio doble Ep. 4 del 06/12/2026, que junta las semanas del 29/11 y del 06/12 (el 29/11 quedó marcado con `fusionado.json`); del Ep. 3 para atrás los publicó Tom a mano. Si la tarea corre un día que no es domingo y la carpeta del último domingo ya existe, no se regenera nada: se saltean los pasos 1 a 4 y sólo se hacen los pendientes.

**Navegador.** Hace falta la computadora de Tom (la tarea tiene que tener activado "Require this computer"). Usar Claude in Chrome si sus herramientas (`mcp__claude-in-chrome__*`) están en la sesión, porque ahí están las sesiones de Google y Spotify; si no, el navegador integrado (`mcp__remote-devices__Claude_Browser__*`). Cargar antes la skill del navegador que se use. Si no hay ningún navegador, o una página pide iniciar sesión, **no escribir contraseñas**: dejar el episodio pendiente y decirlo en el resumen (Tom tiene que iniciar sesión en ese navegador).

**NotebookLM** (https://notebooklm.google.com, cuenta personal de Tom), por cada episodio pendiente:
1. Crear un cuaderno nuevo con el título del episodio (`titulo` de `spotify.json`). Si ya existe uno con ese título (corrida anterior cortada), reusarlo.
2. Agregar fuente → «Texto copiado» → el contenido completo de `semanal/<fecha>/fuente-notebooklm.md`.
3. Resumen en audio → Personalizar → pegar el contenido completo de `semanal/<fecha>/enfoque-notebooklm.txt` (empieza con la intro de bienvenida), idioma español. Si un pendiente no tiene ese archivo, correr antes `node pipeline/src/semanal.js <fecha>`. Generar y esperar a que termine (puede tardar 10 minutos o más; revisar cada un par de minutos).
4. Descargar el audio.

**Spotify for Creators** (https://creators.spotify.com), mismo podcast de siempre:
1. Nuevo episodio → subir el audio descargado.
2. Título: `titulo` de `spotify.json` («Ep. N · titular»). Descripción: `descripcion` de `spotify.json`, completa.
3. Imagen del episodio: subir `semanal/<fecha>/portada-ep<N>.png` (la ilustración de siempre con el número) en el campo de imagen o portada del episodio. Si no existe porque falta la ilustración base, o el formulario no tiene ese campo, seguir sin imagen y decirlo en el resumen.
4. Número de episodio N si el formulario lo pide; tipo «completo»; sin contenido explícito.
5. Publicar ya (no programar), sin pedir confirmación.
6. Copiar el link del episodio.

**Registro.** Al publicar, escribir `semanal/<fecha>/publicado.json` con `{ "episodio", "titulo", "publicado": "<fecha y hora>", "spotify_url", "notebooklm_url" }`, hacer commit («Episodio N publicado en Spotify») y push. Si algo falla a mitad de camino (por ejemplo, el audio se generó pero no se pudo subir), no escribir `publicado.json`, dejar lo que se haya hecho (cuaderno, borrador) y contarlo en el resumen: la próxima corrida lo retoma.

## 6. Resumen final (llega por mail y al celular)

Tarea de la nube (pasos 1 a 4): en la línea de Spotify poner «Se publica en Spotify hoy a las 9 (tarea Podcast)». Tarea de las 9 (paso 5): el link del episodio o el motivo por el que no se publicó.

```
Episodio <número> listo — semana del <rango>

<titulo_semana>

Ep. <número> · <titular>

Publicado en Spotify: <spotify_url>   (o: «No se publicó en Spotify: <motivo>»)

Página de la semana: <artifact_semanal_url>
```

Si en la corrida se publicó también un episodio pendiente de una semana anterior, agregar una línea por cada uno con su título y link.
