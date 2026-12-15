import json
C="2026-12-15T06:44:00-03:00"
def F(url,medio,titulo,fecha): return {"url":url,"medio":medio,"titulo":titulo,"fecha_publicacion":fecha,"consultado":C}
def N(id,sec,tit,baj,cuerpo,fecha,imp,fuentes,inc="",dest=None,dos=True,tipo="hecho"):
    n={"id":id,"seccion":sec,"titulo":tit,"bajada":baj,"cuerpo":cuerpo,"tipo":tipo,"fecha_acontecimiento":fecha,"importancia":imp,"sensible_al_tiempo":True,"verificado_en_dos_fuentes":dos,"fuentes":fuentes}
    if inc: n["incertidumbres"]=inc
    if dest: n["seccion_destino"]=dest
    return n

f_sa=F("https://siliconangle.com/2026/12/14/google-releases-new-gemini-agent-major-gemini-live-upgrade/","SiliconANGLE","Google releases new Gemini agent, major Gemini Live upgrade","2026-12-14")
f_lds=F("https://letsdatascience.com/news/google-launches-gemini-agent-for-personal-use-in-four-countr-809d1086","Let's Data Science","Google launches Gemini agent for personal use in four countries","2026-12-14")
f_dev=F("https://dev.to/paullovelace/googles-gemini-agent-is-free-now-4-countries-for-the-agent-tab-70-languages-for-live-4e9p","DEV Community","Google's Gemini Agent Is Free Now: 4 Countries for the Agent Tab, 70+ Languages for Live","2026-12-14")

principal=N("gemini-agente-gratis","principal",
 "Google regala su agente Gemini: trabaja en segundo plano con el correo, la agenda y los archivos",
 "Arrancó en Estados Unidos, Canadá, Australia y Corea del Sur; a la Argentina no llega por ahora.",
 ["Google empezó a habilitar el lunes 14 de diciembre una pestaña «Agente» en la aplicación Gemini para cuentas personales, sin costo. El agente funciona como una sola conversación continua que no se reinicia: a la mañana arma un resumen con los correos importantes, las tareas pendientes y los choques de agenda, avisa durante el día si surge algo y puede encargarse de trámites que combinan Gmail, Calendar, Drive y la web. Está disponible en Android, iOS, la web, macOS y Windows, y se habilita de a poco, cuenta por cuenta.",
  "La diferencia con un chat común es que el trabajo sigue aunque el usuario cierre la aplicación. Según Google, cada tarea corre en una máquina virtual aislada por hardware dentro de su nube, y el avance se puede revisar en cualquier momento desde la sección «Actividad». Josh Woodward, vicepresidente a cargo de la aplicación, presentó la novedad como un asistente que se adelanta a lo que el usuario necesita. Más adelante, prometió la empresa, podrá mandar mensajes de texto en nombre del usuario y completar compras con un protocolo de comercio propio.",
  "La gratuidad es el dato fuerte: hasta hace semanas, las funciones de agente de Gemini eran un beneficio de los planes pagos. Pero el alcance geográfico es corto. El lanzamiento cubre sólo cuatro países y Google habla de sumar otros «a principios del año próximo», sin lista. El pago con Google Pay queda limitado a Estados Unidos y las llamadas a comercios también tienen restricciones por país. La empresa no publicó tasas de éxito, costo por tarea ni topes de uso, y no aclaró cuánto durará el acceso gratuito.",
  "El anuncio llegó el mismo día en que OpenAI presentó Skydive, su agente que maneja la Mac por voz, reservado a los planes más caros de ChatGPT (página 2). Los dos movimientos muestran hacia dónde va la competencia: asistentes que no sólo responden sino que ejecutan tareas por su cuenta. Para quien vive en la Argentina, lo inmediato es la mejora de Gemini Live, que sí se despliega en todo el mundo; el agente completo habrá que esperarlo. Google recuerda que Gemini ya hace tareas cotidianas gratis en más de 190 países, pero la pestaña de agente, con su trabajo en segundo plano, es otra cosa."],
 "2026-12-14",5,[f_sa,f_lds,f_dev],
 "Las fuentes difieren en qué países permiten llamadas a comercios (sólo Estados Unidos según Let's Data Science; también Canadá, Australia y Nueva Zelanda según DEV). No se abrió el blog de Google; las citas salen de SiliconANGLE. La aplicación de Gemini en Argentina no figura entre los países del agente.")

notas=[]
# IA
notas.append(N("openai-skydive","ia",
 "OpenAI lanza Skydive: ChatGPT maneja la Mac por voz y mirando la pantalla en vivo",
 "Funciona con GPT-6.1 Terra y, al principio, sólo para los planes Pro y Business Premium.",
 ["OpenAI presentó el lunes 14 Skydive, una función de la aplicación de ChatGPT para macOS que recibe un video continuo de la pantalla y el audio del micrófono, y con eso hace clics, escribe y se desplaza por cualquier programa mientras el usuario le habla.",
  "La empresa dice que responde 17 veces más rápido que su función anterior de uso de computadora con el mismo modelo, GPT-6.1 Terra, y 26 veces más en el modo «más rápido». En la prueba OSWorld 2.1, según OpenAI, mantiene la precisión y termina cada tarea en unos 2 minutos en lugar de 11. Son cifras propias, sin verificación externa.",
  "No tiene precio aparte: consume la misma cuota que ChatGPT y Codex. OpenAI estima unas 5 horas semanales en Pro 100, 10 en Pro 200 y 25 en Pro 500. Queda afuera de la Unión Europea, el Reino Unido y Suiza, y todavía no hay versión para Windows. OpenAI aseguró que no guarda el video ni el audio, salvo un resumen en texto si sus sistemas de seguridad marcan la sesión. El mismo día unificó ChatGPT y el modo de agente «Work» en una sola interfaz."],
 "2026-12-14",5,[F("https://venturebeat.com/orchestration/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime","VentureBeat","OpenAI unveils Skydive, a persistent audio-visual agent that controls your entire computer by voice in near realtime","2026-12-14"),
  F("https://macdailynews.com/2026/12/14/openai-launches-skydive-a-new-voice-powered-way-to-control-your-mac-with-chatgpt/","MacDailyNews","OpenAI launches Skydive, a new voice-powered way to control your Mac with ChatGPT","2026-12-14")],
 "Las horas por plan son estimaciones de OpenAI. No se abrió el blog de OpenAI."))
notas.append(N("deepseek-flash-1214","ia",
 "DeepSeek actualiza su modelo Flash con uso de computadora y casi triplica su puntaje en SWE-sweep",
 "La versión 1214 es de pesos abiertos, con licencia MIT, y mantiene el precio.",
 ["DeepSeek publicó el lunes 14 V4.1-Flash-1214, una actualización de su modelo rápido que agrega llamadas a herramientas en paralelo y control de escritorio en macOS 14 o posterior y Windows 11. Los pesos están en Hugging Face con licencia MIT; correrlos en casa exige unos 614 GB de memoria de video, el equivalente a un servidor con ocho GPU H200.",
  "Según los números de la propia empresa, en SWE-sweep pasa de 4,9% a 13,1%, por encima del 11,6% que DeepSeek le atribuye a GPT-6.2 Sol y del 10,1% de Claude Opus 5.5; en Terminal-Bench 4.1 sube de unos 39 a 61,1 y en OSWorld 2.1 llega a 83,3. En investigación matemática sigue detrás de los modelos de OpenAI y Anthropic.",
  "El precio por millón de tokens no cambia: US$ 0,15 a 0,30 de entrada y 0,60 a 1,20 de salida según el horario, muy por debajo de los rivales estadounidenses. El nombre de API «deepseek-flash» ya apunta a la versión nueva."],
 "2026-12-14",4,[F("https://www.marktechpost.com/2026/12/14/deepseek-v4-1-flash-1214-computer-use/","MarkTechPost","DeepSeek-V4.1-Flash-1214 Adds Computer Use and Parallel Tool Calls","2026-12-14"),
  F("https://stable-learn.com/en/deepseek-v41-flash-1214-release","StableLearn","DeepSeek-V4.1-Flash-1214 Released: Terminal Bench 4.1 Rises From 38.9 to 61.1, Pricing Unchanged","2026-12-14")],
 "Los puntajes son de DeepSeek; la columna de la versión anterior la compilaron medios. El valor previo de Terminal-Bench 4.1 es 38,9 o 39,2 según la fuente."))
notas.append(N("amodei-60-minutes","ia",
 "Amodei: «No sabemos cómo funcionan» los modelos, pero ninguno es demasiado peligroso para lanzarlo",
 "El jefe de Anthropic habló en 60 Minutes dos días antes de que se liberaran acciones de la empresa.",
 ["Dario Amodei, director ejecutivo de Anthropic, respondió con un «No» a la pregunta de si la empresa había construido un modelo demasiado peligroso o impredecible como para publicarlo, en una entrevista que emitió el domingo 13 el programa 60 Minutes de CBS. En la misma charla admitió que no se entiende del todo cómo funcionan estos sistemas y comparó su desarrollo con hacer crecer una planta más que con diseñar un puente.",
  "Amodei dio cifras de cuánto acelera la IA el trabajo interno: un 5% hace dos años, 10% hace un año y entre 20% y 30% hace seis meses en el desarrollo de los modelos siguientes. A los críticos que ven más de 10% de probabilidad de catástrofe en una década les respondió que el riesgo es mucho menor."],
 "2026-12-13",4,[F("https://www.foxnews.com/live-news/ai-news-models-safety-anthropic-12-14-26","Fox News","Anthropic CEO denies models are too dangerous to release, admits 'we don't know' how they work","2026-12-14"),
  F("https://www.fool.com/investing/breakfast-news/2026/12/14/breakfast-news/","The Motley Fool","Breakfast News: Anthropic CEO's Take on AI","2026-12-14"),
  F("https://www.fastcompany.com/91657690/anthropic-lockup-period-timeline-first-expiry-date-ant-stock-impact","Fast Company","Anthropic's first share lockup period is expiring: What it means for ANT stock","2026-12-14")],
 "Bloomberg no se pudo abrir. La cantidad de acciones que se liberan hoy difiere: hasta 174 millones según Fast Company, hasta 303 millones según reportes de noviembre."))
notas.append(N("siri-ai-273","ia",
 "Siri AI suma idiomas y acciones en iOS 27.3, pero ahora tiene un tope diario de uso",
 "Apple dejó para más adelante Siri Recap y Live Rewind, las funciones del reloj que escuchan conversaciones.",
 ["Con las actualizaciones 27.3 del lunes 14, Siri AI puede hacer tareas más complejas en Calendario, Mensajes, Mail, Safari, Fotos, Notas y Mapas, y actuar sobre hasta mil correos, mensajes, fotos o archivos en un solo pedido. Suma chino tradicional, noruego, turco y vietnamita a los idiomas que ya tenía, entre ellos el español, y llega al HomePod mini 2. Sigue en beta.",
  "Apple aclaró que las funciones que corren en sus servidores, Siri AI incluida, tienen límites de uso diarios que varían según la demanda; no publicó cifras. Los pedidos básicos, como alarmas y temporizadores, siguen andando después del tope.",
  "Siri Recap, que resume las conversaciones del día, y Live Rewind, que transcribe los últimos 15 segundos, quedaron fuera de watchOS 27.3. Apple dijo que quiere pulirlas; en New Hampshire se revisan por las leyes de consentimiento de grabación."],
 "2026-12-14",3,[F("https://www.apple.com/newsroom/2026/12/apple-expands-siri-ai-to-be-even-more-helpful-with-27-3-software-updates/","Apple Newsroom","Apple expands Siri AI to be even more helpful with 27.3 software updates","2026-12-14"),
  F("https://mlq.ai/news/apple-ships-ios-273-with-a-bigger-siri-ai-but-delays-siri-recap/","MLQ.ai","Apple ships iOS 27.3 with a bigger Siri AI but delays Siri Recap","2026-12-14"),
  F("https://tidbits.com/2026/12/14/%EF%A3%BFos-27-3-expands-siri-ai-redesigns-health-and-adds-safari-vertical-tabs/","TidBITS","OS 27.3 Expands Siri AI, Redesigns Health, and Adds Safari Vertical Tabs","2026-12-14")],
 "La revisión de New Hampshire la cuenta MLQ.ai; Apple no la mencionó."))
notas.append(N("gemini-live-4","ia",
 "Gemini Live pasa al modelo Gemini 4 Live y sigue trabajando después de cortar",
 "La mejora es gratis y se despliega en todo el mundo, en más de 70 idiomas.",
 ["Junto con el agente, Google actualizó Gemini Live, su modo de conversación por voz, al modelo Gemini 4 Live. Ahora puede actuar sobre lo que ve por la cámara o en la pantalla compartida y dejar tareas corriendo cuando el usuario cuelga. Según Google, tarda menos de un tercio que antes en empezar a responder y las respuestas de voz son más de 30% más rápidas; no publicó cómo lo midió.",
  "A diferencia del agente, la mejora se despliega gratis en Android e iOS en todos los países donde Live está disponible, en más de 70 idiomas."],
 "2026-12-14",3,[f_sa,f_lds,f_dev],
 "DEV dice que el Reino Unido y el Espacio Económico Europeo quedan excluidos por ahora; las otras fuentes no lo mencionan."))
# EMPRESAS
notas.append(N("oracle-q2","empresas",
 "Oracle supera lo esperado con la nube creciendo 80%, pero quema US$ 24.400 millones en el trimestre",
 "La cartera de contratos llegó a US$ 638.000 millones y la empresa dice tener financiado su plan de IA.",
 ["Oracle presentó el lunes 14, después del cierre, los resultados de su segundo trimestre fiscal, terminado el 30 de noviembre. Facturó US$ 22.100 millones, 38% más que un año antes y unos US$ 770 millones por encima de lo que esperaban los analistas. La nube aportó US$ 14.300 millones (+80%) y la infraestructura, el negocio que alquila capacidad a las empresas de IA, US$ 10.000 millones, un 146% más. Software, hardware y servicios bajaron.",
  "La ganancia por acción fue de US$ 1,58 según las normas contables y de US$ 2,04 ajustada. Las obligaciones de desempeño remanentes, los contratos firmados que todavía no se facturan, sumaron US$ 638.000 millones, US$ 115.000 millones más que hace un año; en el trimestre se firmaron US$ 42.000 millones en contratos nuevos con Google, Meta y otros.",
  "El costo es la caja: el flujo de fondos libre fue negativo en US$ 24.400 millones porque adelantó la construcción de centros de datos. Oracle mantuvo su previsión de inversión de US$ 90.000 a 95.000 millones para el año fiscal y dijo que unos US$ 110.000 millones los cubren clientes y proveedores con anticipos, equipos propios o financiación. En el trimestre levantó US$ 20.000 millones, la mitad en acciones a US$ 116 y la otra mitad en bonos.",
  "Para el tercer trimestre proyecta crecer entre 36% y 40% en dólares y espera volver a un flujo de caja positivo en la segunda mitad del año fiscal 2028."],
 "2026-12-14",5,[F("https://www.oracle.com/news/announcement/q2fy27-earnings-release-2026-12-14/","Oracle","Oracle Announces Strong Q2 Results, Beating Revenue Guidance by Nearly $1 Billion","2026-12-14"),
  F("https://www.gurufocus.com/news/9255553/oracle-q2-fy2027-earnings-revenue-of-22089-million-beats-estimates-gaap-eps-of-158-tops-153-forecast","GuruFocus","Oracle Q2 FY2027 Earnings: Revenue of $22,089 Million Beats Estimates, GAAP EPS of $1.58 Tops $1.53 Forecast","2026-12-14")],
 "No se pudo abrir CNBC; no se confirmó la reacción de la acción después del cierre. La estimación de los analistas (US$ 21.316 millones) sale de GuruFocus."))
notas.append(N("cloudflare-86","empresas",
 "Cloudflare firma un contrato de US$ 8.600 millones con una empresa de IA que no nombra",
 "Es a siete años y casi todo es poder de cómputo en procesadores convencionales.",
 ["Cloudflare anunció el lunes 14 un acuerdo por más de US$ 8.600 millones a siete años con «una empresa líder de IA de Estados Unidos» cuyo nombre no dio. Se divide en US$ 7.900 millones de infraestructura de cómputo con CPU, los procesadores de uso general, y más de US$ 750 millones en servicios de nube. El valor anual promedio supera los US$ 1.200 millones, cerca del 40% de lo que Cloudflare facturará en todo 2026.",
  "Para cumplir tendrá que invertir unos US$ 2.300 millones extra, entre este trimestre y el tercero de 2027. La primera tanda, alrededor del 45% de la capacidad, se entrega a mediados de 2027. La empresa dijo que el contrato casi no cambia sus previsiones de este año: ventas por unos US$ 2.993 millones."],
 "2026-12-14",4,[F("https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000063/net8k12142026exhibit991.htm","SEC (Cloudflare, formulario 8-K)","Cloudflare Announces $8.6B Agreement with Leading U.S.-based AI Company","2026-12-14")],
 "Una sola fuente, primaria. El cliente no fue identificado.",dos=False))
notas.append(N("nvidia-plazos-china","empresas",
 "Nvidia le da a Amazon hasta un año para pagar sus chips y frena envíos a China",
 "Los plazos largos inflaron sus cuentas por cobrar; en China suspendió modelos que cumplen las restricciones.",
 ["Según el Financial Times, Nvidia le concedió a Amazon 364 días para pagar entregas de GPU por decenas de miles de millones de dólares, y a Meta, 90 días, cuando lo habitual es cobrar poco después de la entrega. Las ventas se contabilizan igual como ingresos de 2026. Entre enero y octubre, los días que tarda en cobrar pasaron de 51 a 64.",
  "Por otro lado, CNBC informó que Nvidia avisó a clientes chinos que suspende los envíos de varios chips diseñados para cumplir los controles de exportación de Estados Unidos (L20, RTX Pro 5000 y RTX Pro 6000D) y canceló entregas de prueba de la RTX Pro 5500. No explicó el motivo. China y Hong Kong le dejaron US$ 11.050 millones en el último trimestre."],
 "2026-12-14",4,[F("https://sg.finance.yahoo.com/news/nvidia-offers-amazon-one-payment-062739572.html","Investing.com (vía Yahoo Finanzas)","Nvidia offers Amazon one-year payment window for AI chips, FT reports","2026-12-15"),
  F("https://stocktwits.com/news-articles/markets/equity/nvidia-reportedly-extends-ai-chip-payment-terms-for-top-customers-stop-sale-of-approved-chips-to-chinese-customers/cN5UujcRaGF","Stocktwits","Nvidia Reportedly Extends AI Chip Payment Terms For Top Customers, Stop Sale Of Approved Chips To Chinese Customers","2026-12-15")],
 "Ni el FT ni CNBC se abrieron directamente; la información llega por Investing.com y Stocktwits. Nvidia no comentó."))
notas.append(N("perplexity-35000","empresas",
 "Perplexity vale US$ 35.000 millones tras una ronda con Nvidia",
 "Su director dice que ya no es un buscador sino un agente de trabajo para empresas.",
 ["Aravind Srinivas, director ejecutivo de Perplexity, anunció el lunes 14 que la empresa cerró una ronda de inversión que la valúa en US$ 35.000 millones, con «respaldo sustancial» de Nvidia. No dijo cuánto dinero levantó ni quiénes más pusieron. En septiembre de 2025 había recibido US$ 200 millones a una valuación de US$ 20.000 millones.",
  "Según Srinivas, los ingresos se multiplicaron por 4,5 en un año, las empresas aportan 48% de la facturación y 74% de los tokens que procesó este año fueron tareas de agentes. La compañía ayudará a mejorar los modelos abiertos Nemotron de Nvidia."],
 "2026-12-14",3,[F("https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/","TechCrunch","Perplexity raises at $35B valuation with participation from Nvidia","2026-12-14"),
  F("https://www.pymnts.com/news/artificial-intelligence/2026/perplexity-secures-35-billion-dollar-valuation-pivots-enterprise-work-agents/","PYMNTS","Perplexity Secures $35 Billion Valuation as It Pivots to Enterprise Work Agents","2026-12-14")]))
notas.append(N("pampa-kaszek-exim","empresas",
 "Argentina y Estados Unidos firman un memorando que abre la puerta a un centro de datos de IA en la Patagonia",
 "Pampa Energía y Kaszek preparan un proyecto de hasta US$ 10.000 millones con US$ 3.500 millones del Eximbank.",
 ["El canciller Pablo Quirno y Michael Kratsios, director de política científica de la Casa Blanca, firmaron el lunes 14, en la cumbre del G20 en Miami, un memorando de cooperación tecnológica que incluye inteligencia artificial y energía nuclear. No fija montos, pero según La Nación habilitaría un financiamiento de unos US$ 3.500 millones del Banco de Exportaciones e Importaciones de Estados Unidos (Eximbank) para un centro de datos de IA en la Patagonia.",
  "El proyecto, de hasta US$ 10.000 millones, es de Pampa Energía, de Marcelo Mindlin, con el fondo Kaszek como socio. Neuquén y Vaca Muerta son la opción principal; Mindlin dijo que el grupo tiene unos 800 megavatios disponibles. Pampa creó en octubre la sociedad Pampa AI y buscaría entrar al Régimen de Incentivo para Grandes Inversiones (RIGI). Las empresas no lo confirmaron oficialmente.",
  "Con los US$ 7.000 millones anunciados en septiembre, el Eximbank movilizaría US$ 10.500 millones hacia la Argentina."],
 "2026-12-14",4,[F("https://www.lanacion.com.ar/economia/de-la-inteligencia-artificial-a-la-energia-nuclear-los-alcances-de-un-nuevo-acuerdo-con-estados-nid14122026/","La Nación","De la IA a la energía nuclear: la Argentina y Estados Unidos firman un nuevo acuerdo en el G20","2026-12-14"),
  F("https://ntcd.mx/noticias-pampa-energia-kaszek-centro-datos-ia-patagonia-10000-millones","NTCD","Pampa Energía y Kaszek preparan un centro de datos de IA de 10,000 millones de dólares en la Patagonia","2026-12-11"),
  F("https://dinamicarg.com/pampa-energia-centro-datos-inteligencia-artificial/","Dinamicarg","Pampa Energía proyecta invertir US$ 10.000 millones en un centro de datos de inteligencia artificial","2026-12-11")],
 "La cifra del Eximbank y el proyecto se apoyan en fuentes sin nombre (Bloomberg Línea, La Nación); Pampa y Kaszek no hicieron anuncio formal. El sitio final no está confirmado."))
notas.append(N("amazon-decart","empresas",
 "Amazon compraría la tecnología y el equipo de la israelí Decart por US$ 7.500 millones",
 "No es una compra de la empresa sino de su software de optimización y sus ingenieros.",
 ["Amazon acordó quedarse con el software y los ingenieros de Decart, una empresa israelí de IA fundada en 2023, en una operación valuada en US$ 7.500 millones, según informó el lunes 14 la radio pública de Nepal citando reportes de prensa. El centro del acuerdo es el «Decart Optimization Stack», que según la empresa baja el costo de correr modelos de IA. Sería una de las mayores salidas de la historia tecnológica de Israel."],
 "2026-12-14",2,[F("https://radionepalonline.com/en/2026/12/14/439983.html","Radio Nepal","Amazon agrees to acquire Decart's AI software and talent in $7.5 billion deal","2026-12-14")],
 "Una sola fuente secundaria, que habla de un acuerdo «reportado». Ni Amazon ni Decart lo confirmaron en lo que se pudo abrir.",dos=False))
notas.append(N("micron-jueves","breve",
 "Micron presenta resultados el jueves con márgenes récord en la mira",
 "Es el termómetro de la demanda de memoria para IA.",
 ["Micron publica el jueves 17, después del cierre, su primer trimestre fiscal. Prometió un margen bruto ajustado de 86,25%, que considera el piso del año, y los analistas esperan ventas por unos US$ 61.900 millones. El mismo jueves presentan Accenture, antes de la apertura, y Nike, a la tarde."],
 "2026-12-14",2,[F("https://www.fool.com/investing/2026/12/04/micron-reports-dec-17-the-memory-cycle-number-to-watch","The Motley Fool","Micron Reports Dec. 17: The Memory-Cycle Number to Watch","2026-12-04"),
  F("https://stocktwits.com/news-articles/markets/equity/what-to-expect-markets-this-week-dec-13-2026/cN5tjQcR9zw","Stocktwits","What To Expect In Markets This Week: ORCL, MU, NKE, BB, ACN Earnings","2026-12-13"),
  F("https://www.fool.com/investing/breakfast-news/2026/12/14/breakfast-news/","The Motley Fool","Breakfast News: Anthropic CEO's Take on AI","2026-12-14")],
 "La estimación de ventas es de Stocktwits.",dest="empresas"))
# TECNOLOGIA
notas.append(N("apple-273","tecnologia",
 "Apple estrena la app Salud rediseñada, pestañas verticales en Safari y un nuevo StandBy",
 "Las versiones 27.3 llegaron el lunes a iPhone, iPad, Mac, Apple Watch y Vision Pro.",
 ["Apple publicó el lunes 14 las actualizaciones 27.3 de todos sus sistemas. La novedad más visible es la aplicación Salud rediseñada para iPhone y iPad, que había aparecido en las betas de la 27.2 y se había retirado antes del lanzamiento. Tiene una pestaña de análisis con corazón, sueño, aptitud física y signos vitales, y otra de longevidad que calcula una «edad de salud» con los datos del Apple Watch. Necesita un iPhone compatible con Apple Intelligence.",
  "Safari suma pestañas verticales en iPad, Mac y el iPhone Duo, el plegable, y un modo oscuro adaptativo para sitios que no lo tienen. Las pestañas se activan en Ajustes de Safari, sección Pestañas. StandBy, la pantalla que muestra el iPhone mientras carga de costado, llega con seis caras nuevas a todos los modelos."],
 "2026-12-14",4,[F("https://www.apple.com/newsroom/2026/12/apple-expands-siri-ai-to-be-even-more-helpful-with-27-3-software-updates/","Apple Newsroom","Apple expands Siri AI to be even more helpful with 27.3 software updates","2026-12-14"),
  F("https://9to5mac.com/2026/12/14/ios-27-3-new-iphone-features","9to5Mac","iOS 27.3 is out with these new iPhone features","2026-12-14"),
  F("https://tidbits.com/2026/12/14/%EF%A3%BFos-27-3-expands-siri-ai-redesigns-health-and-adds-safari-vertical-tabs/","TidBITS","OS 27.3 Expands Siri AI, Redesigns Health, and Adds Safari Vertical Tabs","2026-12-14")],
 "La sección «Para vos» de Salud no está disponible en la Unión Europea ni en China continental."))
notas.append(N("apple-273-seguridad","tecnologia",
 "Las 27.3 corrigen más de 600 fallas de seguridad: conviene actualizar",
 "Apple no marcó ninguna como explotada activamente.",
 ["Además de las funciones nuevas, las actualizaciones 27.3 traen una tanda grande de parches: 137 vulnerabilidades corregidas en iOS y iPadOS, 268 en macOS, 61 en watchOS, 117 en visionOS y 31 en Safari, según el recuento de TidBITS sobre las notas de seguridad de Apple. Ninguna aparece descripta como explotada activamente, la frase que Apple usa cuando hay ataques en curso, pero el volumen justifica no postergar la instalación."],
 "2026-12-14",3,[F("https://tidbits.com/2026/12/14/%EF%A3%BFos-27-3-expands-siri-ai-redesigns-health-and-adds-safari-vertical-tabs/","TidBITS","OS 27.3 Expands Siri AI, Redesigns Health, and Adds Safari Vertical Tabs","2026-12-14")],
 "Las cifras son el recuento de TidBITS; no se abrieron las notas de seguridad de Apple.",dos=False))
notas.append(N("azure-caida","tecnologia",
 "Una falla en el almacenamiento de Azure dejó a IndiGo con más de 250 vuelos cancelados",
 "Microsoft la atribuyó a una posible corrupción de memoria en un agente de sus servidores, no a un ataque.",
 ["Microsoft Azure sufrió desde las 17:30 UTC del domingo 13 (14:30 hora argentina) una degradación en varias regiones, causada por fallas en el Host Agent, el programa que administra sus servidores de almacenamiento. La empresa dijo que encontró indicios de corrupción de memoria, quizás por un cambio reciente de software o configuración, y que no había señales de un incidente de ciberseguridad. Para recuperarse tuvo que reiniciar ese agente servidor por servidor, un proceso que estimó en al menos tres horas.",
  "La aerolínea india IndiGo, que depende de esos servicios, informó problemas intermitentes en la madrugada del lunes y llegó a tener hasta 258 vuelos cancelados en su lista, según Gulf News. Microsoft 365 también tuvo fallas en Planner."],
 "2026-12-13",3,[F("https://newsable.asianetnews.com/india/indigo-airline-services-impacted-by-global-microsoft-azure-outage-articleshow-tuwl81z","Asianet Newsable (ANI)","IndiGo Airline Services Impacted by Global Microsoft Azure Outage","2026-12-14"),
  F("https://gulfnews.com/business/aviation/indigo-hit-by-microsoft-outage-what-passengers-need-to-know-1.500782491","Gulf News","IndiGo hit by Microsoft outage: What passengers need to know","2026-12-14")],
 "El número final de cancelaciones no está confirmado; otras fuentes dan entre 287 y 298."))
notas.append(N("hygon-dcu4g","tecnologia",
 "La china Hygon presenta hoy su GPU DCU-4G y promete supernodos a la altura de los mejores",
 "Es otro intento de Pekín de depender menos de Nvidia.",
 ["Hygon, el fabricante chino de procesadores, tiene previsto presentar hoy, martes 15, en la conferencia HAIC 2026 de Pekín, su nueva GPU DCU-4G junto con un «supernodo», un sistema que agrupa muchos de esos chips para entrenar y correr modelos de IA. Según la prensa china citada por TrendForce, la empresa asegura que el rendimiento de esos supernodos iguala al de los sistemas insignia internacionales, en obvia referencia a Nvidia.",
  "No hay especificaciones ni pruebas publicadas, y Hygon no dijo quién fabrica el chip. La presentación llega el mismo día en que se supo que Nvidia frenó envíos a China (página 3)."],
 "2026-12-15",3,[F("https://www.trendforce.com/news/2026/12/10/news-hygon-reportedly-readies-dcu-4g-gpu-supernodes-for-december-performance-said-to-match-global-flagships/","TrendForce","Hygon Reportedly Readies DCU-4G GPU, Supernodes for December","2026-12-10")],
 "La fuente es previa al evento; la fecha del 15 la dio Caixin, citado por BestHub (no se incluye como fuente). No se confirmó que la presentación ocurriera.",dos=False))
notas.append(N("claude-code-rm","tecnologia",
 "Claude Code ya no deja borrar la carpeta personal ni el disco entero",
 "La versión 2.1.347 bloquea esos «rm» aunque vengan dentro de un script.",
 ["La versión 2.1.347 de Claude Code, del lunes 14, agrega en macOS, Linux y WSL un control que se niega a ejecutar «rm» sobre la carpeta personal, el disco completo o una carpeta de sistema de primer nivel, incluso si el comando está dentro de un script. La protección no corre en los ejecutores autoalojados ni con una carpeta de configuración temporal. La misma versión suma «/eval-builder», en beta, para probar reglas de revisión de código sobre pedidos de cambios viejos."],
 "2026-12-14",2,[F("https://techbytes.app/posts/claude-code-v21347-adds-eval-builder-and-blocks-destructive-rm/","Tech Bytes","Claude Code v2.1.347 adds /eval-builder and blocks destructive rm","2026-12-15")]))

tip={"titulo":"Destrabá en un paso lo que el modo automático te frenó",
 "donde":"Claude Code (terminal)",
 "origen":"Visto en DEV Community y Tech Bytes",
 "texto":["La versión 2.1.347 de Claude Code, del 14 de diciembre, agregó un aviso para cuando el modo automático bloquea una acción y Claude se detiene sin poder hacerla. Varios desarrolladores lo destacaron en DEV Community y Tech Bytes como el cambio más práctico de la versión.",
  "Antes había que escribir una regla de permisos a mano o volver a pedir la tarea. Ahora, si el bloqueado es un comando de terminal, se autoriza con dos teclas, una sola vez o para siempre. Conviene usar «siempre» sólo con comandos que no borran ni publican nada."],
 "pasos":["Actualizá con «claude update» y confirmá con «claude --version» que tenés la 2.1.347 o posterior.",
  "Cuando Claude se detenga porque el modo automático le bloqueó un comando, mirá el aviso que aparece debajo.",
  "Apretá «ctrl+x o» para permitirlo sólo esta vez, o «ctrl+x y» para permitirlo siempre.",
  "Si después te arrepentís, revisá y borrá la regla con «/permissions»."],
 "fuentes":[F("https://dev.to/argumentmoney8117/claude-code-21347-lets-you-test-your-review-rules-on-past-prs-and-refuses-to-rm-your-home-folder-1hb0","DEV Community","Claude Code 2.1.347 Lets You Test Your Review Rules on Past PRs — and Refuses to rm Your Home Folder","2026-12-15"),
  F("https://techbytes.app/posts/claude-code-v21347-adds-eval-builder-and-blocks-destructive-rm/","Tech Bytes","Claude Code v2.1.347 adds /eval-builder and blocks destructive rm","2026-12-15")]}

d={"edicion":{"numero":49,"fecha":"2026-12-15","cierre":"2026-12-15T05:44:00-03:00","lugar":"Villa Urquiza, Buenos Aires","papel":"A4"},
 "finanzas":"@datos/finanzas.json","clima":"@datos/clima.json",
 "portada":{"principal":principal,
  "secundarias":[
   {"titulo":"Skydive maneja la Mac","resumen":"OpenAI lanzó un agente que controla la computadora por voz mirando la pantalla en vivo; según la empresa, 17 veces más rápido.","pagina":2},
   {"titulo":"Oracle crece y quema caja","resumen":"Facturó US$ 22.100 millones, 38% más, con la nube subiendo 80%, pero su flujo de fondos libre fue negativo en US$ 24.400 millones.","pagina":3},
   {"titulo":"IA en la Patagonia","resumen":"Argentina y Estados Unidos firmaron un memorando que abriría US$ 3.500 millones del Eximbank para un centro de datos de Pampa y Kaszek.","pagina":3},
   {"titulo":"Nvidia cobra a un año","resumen":"Le dio a Amazon 364 días para pagar sus chips y a Meta, 90; además frenó envíos de modelos permitidos a China.","pagina":3},
   {"titulo":"DeepSeek, más barato y capaz","resumen":"Su Flash 1214, de pesos abiertos, sube de 4,9% a 13,1% en SWE-sweep sin cambiar el precio, según la propia empresa.","pagina":2},
   {"titulo":"«No sabemos cómo funcionan»","resumen":"Amodei dijo en 60 Minutes que Anthropic no tiene modelos demasiado peligrosos para lanzar, aunque no se entiende del todo su funcionamiento.","pagina":2},
   {"titulo":"Salud y Safari, renovados","resumen":"Apple publicó las versiones 27.3 con la app Salud rediseñada, pestañas verticales y más de 600 fallas de seguridad corregidas.","pagina":4}],
  "agenda":[
   {"cuando":"15 dic","texto":"Vence el primer bloqueo de venta de acciones de Anthropic."},
   {"cuando":"15 dic","texto":"Hygon presenta la GPU DCU-4G en la conferencia HAIC de Pekín."},
   {"cuando":"17 dic","texto":"Accenture presenta resultados antes de la apertura."},
   {"cuando":"17 dic","texto":"Micron y Nike presentan resultados después del cierre."},
   {"cuando":"21 dic","texto":"Anthropic entra al índice Nasdaq-100."},
   {"cuando":"25 ene","texto":"Oracle paga un dividendo de US$ 0,50 por acción."}],
  "llamadas":[
   {"etiqueta":"Claude Tips","texto":"Dos teclas para destrabar el modo automático.","pagina":2},
   {"etiqueta":"Empresas","texto":"Oracle: más nube, menos caja.","pagina":3},
   {"etiqueta":"Tecnología","texto":"Apple renueva Salud y parcha 600 fallas.","pagina":4},
   {"etiqueta":"Hoy","texto":"27° y 17°, soleado; el jueves, 31° y lluvias.","pagina":4}],
  "dato_del_dia":{"etiqueta":"La cifra del día","titulo":"364","texto":"Días que Nvidia le da a Amazon para pagar chips por decenas de miles de millones de dólares, según el Financial Times. A Meta le dio 90."}},
 "notas":notas,"claude_tip":tip,
 "glosario":[
  {"termino":"Uso de computadora (computer use)","definicion":"Capacidad de un modelo de IA de operar programas como una persona: ve la pantalla, hace clics y escribe.","nota_relacionada":"openai-skydive"},
  {"termino":"Obligaciones de desempeño remanentes (RPO)","definicion":"Ingresos ya contratados que la empresa todavía no facturó.","nota_relacionada":"oracle-q2"},
  {"termino":"RIGI","definicion":"Régimen de Incentivo para Grandes Inversiones: beneficios impositivos, aduaneros y cambiarios estables para grandes inversiones en la Argentina.","nota_relacionada":"pampa-kaszek-exim"}],
 "fe_de_erratas":[]}
json.dump(d,open('/home/claude/midiario/ediciones/2026-12-15/contenido.json','w'),ensure_ascii=False,indent=1)
for n in [principal]+notas: print(n['seccion'],len(' '.join(n['cuerpo']).split()),n['id'])
