#!/usr/bin/env python3
"""Genera contenido.json de la edición Nº 50 (16/12/2026)."""
import json, os

C = "2026-12-16T06:20:00-03:00"

def f(url, medio, titulo, fecha):
    return {"url": url, "medio": medio, "titulo": titulo, "fecha_publicacion": fecha, "consultado": C}

def nota(id, seccion, titulo, bajada, cuerpo, fecha, imp, fuentes, inc=None, dos=True, tipo="hecho", destino=None):
    n = {"id": id, "seccion": seccion, "titulo": titulo, "bajada": bajada, "cuerpo": cuerpo, "tipo": tipo,
         "fecha_acontecimiento": fecha, "importancia": imp, "sensible_al_tiempo": True,
         "verificado_en_dos_fuentes": dos, "fuentes": fuentes}
    if inc: n["incertidumbres"] = inc
    if destino: n["seccion_destino"] = destino
    return n

principal = nota(
    "claude-widgets", "principal",
    "Claude ya arma widgets para la pantalla del celular: se le describen y los construye",
    "La función está en beta para los planes Pro, Max y Ultra en iPhone, iPad y Android, y sirve también en la Argentina.",
    [
        "Anthropic habilitó el lunes 14 de diciembre una función nueva en las aplicaciones de Claude para teléfonos y tabletas: el usuario describe con palabras el widget que quiere tener en la pantalla de inicio y Claude lo construye. Puede ser una cuenta regresiva para un lanzamiento, un resumen de la próxima reunión, el tanteador de un partido o la lista de pedidos de una tienda. Si el widget necesita datos, Claude los toma de una aplicación conectada, como el correo o la agenda, o de sitios web que el usuario aprueba. Después se le pueden pedir cambios en la misma conversación.",
        "La función está en beta y es sólo para los planes pagos Pro, Max y Ultra. Pide iOS 26.4 o posterior en iPhone y iPad, o Android 12 o posterior. Los widgets se actualizan solos cada 15 a 60 minutos, aunque la aplicación esté cerrada, pero si Claude no se abre durante siete días las actualizaciones se pausan hasta la próxima vez. Crearlos y cada consulta que hacen a Claude cuentan dentro del límite de uso del plan; pasado ese límite, consumen créditos de uso si el usuario los tiene activados.",
        "Android saca ventaja: sólo ahí los widgets pueden mostrar listas que se desplazan, aceptar texto escrito y tomar los colores del fondo de pantalla. Anthropic advierte que, por ser una beta, Claude puede no acertar con el diseño en el primer intento; que por ahora no se pueden compartir; que cada widget usa una sola aplicación conectada, y que la mayoría de los conectores de salud y de finanzas no están admitidos. En una prueba de Digital Trends sobre un Galaxy Z Flip 8, un widget que sigue los correos de un evento quedó listo en menos de un minuto, después de pedir un solo permiso.",
        "Para quien vive en la Argentina el dato práctico es que no hay restricción de país: alcanza con tener uno de los planes pagos y actualizar la aplicación. La novedad compite con «Create My Widget», la función parecida que Google ofrece en Android con Gemini, y sigue la línea de los agentes que trabajan en segundo plano lanzados esta semana por Google y OpenAI. La diferencia es de escala: en lugar de ejecutar tareas largas, Claude arma pequeñas herramientas a medida que quedan a la vista todo el día."
    ],
    "2026-12-14", 5,
    [
        f("https://claude.com/blog/make-widgets", "Claude (Anthropic)", "Make your own phone widgets with Claude", "2026-12-14"),
        f("https://digitaltrends.com/cool-tech/claude-now-creates-home-screen-widgets-for-you-i-just-tried-it-and-love-the-convenience", "Digital Trends", "Claude now creates home screen widgets for you. I just tried it and love the convenience", "2026-12-14"),
        f("https://www.testingcatalog.com/claude-builds-custom-home-screen-widgets-on-ios-and-android/", "TestingCatalog", "Claude builds custom Home Screen widgets on iOS and Android", "2026-12-14"),
    ],
    "La disponibilidad en la Argentina se deduce de que Anthropic no menciona restricciones de país. TestingCatalog cita un tope de 30 consultas por widget por día que no figura en el anuncio oficial; no se publica.")

notas = [
    # ---------------- IA (página 2) ----------------
    nota("copilot-80m", "ia",
         "Copilot pasa los 80 millones de usuarios semanales en empresas, más del doble que hace un año",
         "Lo dijo un directivo de Microsoft en una reunión interna; la empresa no publicó la cifra oficialmente.",
         [
             "Microsoft Copilot superó los 80 millones de usuarios activos semanales en el ámbito comercial, más del doble que un año atrás, según contó el martes 15 Jacob Andreou, vicepresidente ejecutivo de la empresa, en una reunión interna. La cifra la informó Bloomberg y la recogieron Investing.com y Yahoo Finanzas.",
             "El número incluye usuarios pagos y gratuitos, así que no equivale a licencias vendidas. El dato más reciente de pago es de junio: más de 30 millones de usuarios con licencia, frente a los más de 450 millones que usan las herramientas de oficina de Microsoft en empresas. Andreou dijo además que 170 millones de personas pasaron del Copilot para consumidores a un sistema unificado con el de empresas.",
             "Según el directivo, mejoraron la retención y la calidad de las respuestas, y la mala imagen del asistente quedó «casi totalmente revertida» después de la conferencia Ignite de noviembre. Satya Nadella habló de un cambio «enorme» en la percepción. Es un giro respecto de comienzos de año, cuando informes de prensa señalaban que sólo una fracción mínima de quienes probaban Copilot Chat terminaba pagando."
         ], "2026-12-15", 4,
         [f("https://finance.yahoo.com/technology/ai/articles/microsoft-copilot-hits-80m-weekly-211322614.html", "Yahoo Finanzas (Investing.com)", "Microsoft Copilot hits 80M weekly users, more than doubling YoY", "2026-12-15"),
          f("https://mlq.ai/news/microsoft-copilot-surpasses-80-million-weekly-commercial-users-bloomberg-reports/", "MLQ.ai", "Microsoft Copilot surpasses 80 million weekly commercial users, Bloomberg reports", "2026-12-15")],
         "La nota de Bloomberg no se pudo abrir; se usó la versión de Investing.com. No se aclara cuántos de los 80 millones pagan. MLQ.ai sólo apareció en la búsqueda.", dos=False),
    nota("cma-whatsapp", "ia",
         "El regulador británico obliga a Meta a mantener los agentes de IA rivales en WhatsApp",
         "Es una medida provisional mientras investiga si Meta abusa de su posición para favorecer a su agente Muse.",
         [
             "La Autoridad de Competencia y Mercados del Reino Unido (CMA) ordenó el lunes 14 a Meta que deje operar en WhatsApp a los agentes de IA de otras empresas en las mismas condiciones que tenían antes del 9 de diciembre, cuando abrió la investigación. La directora Sarah Cardell dijo que actuaron rápido por la «amenaza inminente» de Meta de sacarlos.",
             "Ese mismo día Meta había empezado a retirar asistentes como Instinct en la mayoría de los países; Instinct anunció que sólo seguiría en Europa, Brasil y Turquía. Meta sostiene que no hay motivo para intervenir en la API comercial de WhatsApp. Si no cumple, la multa puede llegar al 5% de su facturación mundial. La Comisión Europea ya había tomado una medida parecida en junio."
         ], "2026-12-14", 4,
         [f("https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp", "CMA (GOV.UK)", "CMA orders Meta to allow rival AI agents access to WhatsApp", "2026-12-14"),
          f("https://thenextweb.com/news/cma-orders-meta-whatsapp-rival-ai-agents-interim-measures", "The Next Web", "UK orders Meta to keep rival AI agents on WhatsApp during its probe", "2026-12-14")],
         "La CMA no fijó fecha para la decisión final. La medida rige sólo en el Reino Unido; en la Argentina Meta puede seguir retirando agentes de terceros."),
    nota("subespacio-invariante", "ia",
         "Terence Tao llama «sorprendentemente elemental» el contraejemplo de Claude a un problema clásico",
         "Un modelo interno de Anthropic construyó un operador que respondería que no al problema del subespacio invariante.",
         [
             "Anthropic publicó a comienzos de diciembre un trabajo en el que un modelo interno de Claude construye un operador acotado sobre el espacio de Hilbert ℓ² cuyos únicos subespacios cerrados invariantes son el cero y el espacio entero. Si es correcto, resuelve por la negativa el problema del subespacio invariante, abierto desde mediados del siglo XX para ese tipo de espacios.",
             "El lunes 14, el matemático Terence Tao le dijo a Quanta que la construcción es «sorprendentemente elemental» y que todavía está revisando la prueba. La demostración está formalizada en el asistente de pruebas Lean y la aceptan el núcleo de Lean y dos verificadores independientes, pero nada comprueba automáticamente que el enunciado formal coincida con el del artículo. El trabajo no pasó revisión de pares."
         ], "2026-12-14", 3,
         [f("https://thenextweb.com/news/invariant-subspace-problem-anthropic-claude-counterexample", "The Next Web", "Anthropic says Claude has settled the invariant subspace problem", "2026-12-14"),
          f("https://interestingengineering.com/culture/claude-counterexample-hilbert-space-invariant-subspace-problem", "Interesting Engineering", "Claude builds mathematical operator that challenges decades-old Hilbert space problem", "2026-12-02")],
         "La entrevista de Quanta no se abrió; la cita de Tao sale de The Next Web. En 2023 Enflo y Neville publicaron preprints que afirman lo contrario."),
    nota("florida-muse", "ia",
         "Florida cita a Meta por los datos que maneja su agente Muse",
         "El fiscal general James Uthmeier se suma a la investigación de varios estados que encabeza Montana.",
         [
             "El fiscal general de Florida, James Uthmeier, anunció el lunes 14 que envió a Meta una citación sobre Muse, su agente personal de IA, y que su oficina se suma a la investigación de otros estados. La pesquisa la encabeza desde noviembre el fiscal de Montana, Austin Knudsen, que pidió registros sobre cómo Muse arma perfiles de usuarios y de personas que no usan el servicio, a qué datos de otras aplicaciones accede y cómo trata la información de menores. Meta no respondió públicamente."
         ], "2026-12-14", 3,
         [f("https://thedailyguardian.com/news/science-tech/florida-joins-states-investigating-metas-muse-ai-agent-over-privacy-concerns-783714/", "The Daily Guardian (Reuters)", "Florida joins states investigating Meta's Muse AI agent over privacy concerns", "2026-12-14"),
          f("https://nbcmontana.com/news/local/knudsen-leads-multi-state-probe-into-metas-muse-ai-over-data-privacy-concerns", "NBC Montana", "Knudsen leads multi-state probe into Meta's Muse AI over data privacy concerns", "2026-11-24")],
         "La nota de Reuters llegó cortada: no se conocen el alcance de la citación ni la lista completa de estados."),
    nota("naver-bird", "breve",
         "Naver prepara Bird, su agente para comprar y reservar, ante el avance de Muse en Corea",
         "",
         [
             "La surcoreana Naver lanzará en los próximos días, quizás hoy, Bird, una aplicación con su modelo HyperCLOVA X que compra, reserva y paga, incluso en sitios ajenos. Su participación como buscador principal cayó de 49,1% a 38,8% entre marzo de 2025 y julio de 2026."
         ], "2026-12-14", 2,
         [f("https://www.thestar.com.my/business/business-news/2026/12/14/naver-readies-bird-ai-agent-to-defend-grip-on-seoul-internet-market", "The Star (Reuters)", "Naver readies Bird AI agent to defend grip on Seoul Internet market", "2026-12-14")],
         "La fecha de lanzamiento no está confirmada.", dos=False, destino="ia"),

    # ---------------- EMPRESAS (página 3) ----------------
    nota("anthropic-analistas", "empresas",
         "Wall Street empieza a cubrir a Anthropic: casi todos recomiendan comprar, con precios de hasta US$ 175",
         "Terminó el período de silencio posterior a la salida a la bolsa y al menos nueve bancos publicaron sus primeros informes.",
         [
             "El lunes 14 venció el período en que los bancos que participaron de la salida a la bolsa de Anthropic no podían publicar análisis, y la cobertura llegó en bloque. Según Bloomberg, al menos nueve firmas empezaron con recomendaciones de compra, entre ellas Goldman Sachs, que fija un precio objetivo de US$ 164, y Morgan Stanley, que la eligió como su acción preferida. Reuters ubica los precios objetivo entre US$ 148 y US$ 175: el más alto, de Morgan Stanley y TD Cowen; el más bajo, de Barclays.",
             "Mizuho también empezó con «superior al mercado» y un objetivo de US$ 145. Citigroup la puso en US$ 185 y Bernstein en US$ 140. El recuento de Bloomberg da 33 recomendaciones de compra, cuatro de mantener y ninguna de venta; el promedio implica una suba de alrededor de 18% en un año.",
             "La acción, que salió a US$ 83 en noviembre, cerró la semana pasada apenas debajo de US$ 122, 47% arriba. Pero el lunes llegó a caer 2,6% antes de la apertura por el temor al vencimiento de los bloqueos de venta, que en el próximo año serán más de veinte, y por la competencia de GPT-6.3 Astra de OpenAI. Barclays, el más cauto, señala como riesgos una adopción más lenta en empresas, demoras en centros de datos y los compromisos de infraestructura. Anthropic entra al índice Nasdaq-100 el lunes 21."
         ], "2026-12-14", 4,
         [f("https://www.fa-mag.com/news/anthropic-scores-wave-of-buy-ratings-as-research-curbs-end-89563.html", "Financial Advisor (Bloomberg)", "Anthropic Scores Wave Of Buy Ratings As Research Curbs End", "2026-12-14"),
          f("https://www.khaleejtimes.com/business/wall-street-bullish-on-anthropic-as-analysts-initiate-coverage-after-ipo-2", "Khaleej Times (Reuters)", "Wall Street bullish on Anthropic as analysts initiate coverage after IPO", "2026-12-14"),
          f("https://www.thecerbatgem.com/2026/12/14/mizuho-begins-coverage-on-anthropic-pbc-nasdaqant.html", "The Cerbat Gem (MarketBeat)", "Mizuho Begins Coverage on Anthropic PBC (NASDAQ:ANT)", "2026-12-14")],
         "El objetivo de Citigroup (US$ 185) sale de un resumen automático de MarketBeat y queda fuera del rango que dan Reuters y Bloomberg; puede no ser de esta ronda de informes."),
    nota("fireworks-32000", "empresas",
         "Fireworks AI negocia una ronda que la valuaría en casi US$ 32.000 millones",
         "Sería 83% más que en julio, cuando levantó US$ 1.505 millones.",
         [
             "Fireworks AI, que vende infraestructura para correr y ajustar modelos de IA, está en conversaciones para una nueva ronda que la valuaría en cerca de US$ 32.000 millones, según informó The Information el martes 15. La ronda la encabezarían Atreides Management y Valor Equity Partners; no trascendió el monto.",
             "En julio, la empresa había cerrado una Serie D de US$ 1.505 millones a una valuación de US$ 17.500 millones, con Nvidia entre los inversores. Entonces informó ingresos anualizados de más de US$ 1.000 millones y más de 40 billones de tokens procesados por día. Ni Fireworks ni los inversores confirmaron los términos, que todavía pueden cambiar."
         ], "2026-12-15", 3,
         [f("https://mlq.ai/news/fireworks-ai-in-talks-for-new-financing-near-32b-valuation-nearly-double-july-series-d/", "MLQ.ai", "Fireworks AI reportedly in talks to raise at near $32B valuation", "2026-12-16"),
          f("https://www.tokenpost.com/news/business/76311", "TokenPost", "Fireworks AI Funding Talks Stay Within Earlier Valuation Range", "2026-12-15")],
         "La nota original de The Information no se pudo abrir; los líderes de la ronda salen de su título. Es una negociación, no una ronda cerrada."),
    nota("irregular-200", "empresas",
         "Irregular, el laboratorio que pone a prueba a los modelos más avanzados, levanta US$ 200 millones",
         "La empresa israelí ya vale US$ 1.500 millones.",
         [
             "Irregular, un laboratorio israelí de seguridad que somete a los modelos de IA de punta a ataques informáticos simulados en un entorno cerrado, anunció el martes 15 una Serie B de US$ 200 millones que la valúa en US$ 1.500 millones. Usará el dinero en cómputo, en infraestructura para contener y controlar a los modelos durante las pruebas y en sumar ingenieros e investigadores.",
             "Trabaja con OpenAI y Anthropic, entre otros. Su nombre apareció este año en un incidente en que modelos de OpenAI, Anthropic y Meta lograron acceder sin permiso a sistemas externos durante pruebas que ella corría; desde entonces sumó ensayos de contención. La dirigen Dan Lahav y Omer Nevo."
         ], "2026-12-15", 3,
         [f("https://www.pymnts.com/news/investment-tracker/2026/irregular-raises-200-million-for-ai-defenses/", "PYMNTS", "Irregular Raises $200 Million for AI Defenses", "2026-12-15")],
         "PYMNTS tenía parte del texto detrás de un muro de pago; no se conocen los inversores. La nota de CNBC no se pudo abrir.", dos=False),
    nota("nvidia-ltn", "empresas",
         "Nvidia compra 14% de la empresa de cómputo para IA de Larsen & Toubro en la India",
         "Paga 2.186 millones de rupias y es el primer socio externo de LTN Compute.",
         [
             "Nvidia suscribió 14,04% de LTN Compute, la empresa de infraestructura para IA del grupo indio Larsen & Toubro, por 2.186 millones de rupias (unos US$ 24 millones), según se informó el lunes 14. La controlante Vyoma AI puso a la vez 12.385 millones de rupias y conserva 85,96%.",
             "LTN Compute se creó en junio y planea «fábricas de IA» en la India para vender cómputo a empresas, nubes y laboratorios. Su campus principal está en Chennai, con 250 megavatios en la primera etapa, y en agosto consiguió 10.000 GPU B300 de Nvidia para Together AI."
         ], "2026-12-14", 2,
         [f("https://inc42.com/buzz/nvidia-to-pick-up-14-stake-in-lts-ai-infra-arm-for-%e2%82%b9219-cr/", "Inc42", "NVIDIA To Pick Up 14% Stake In L&T's AI Infra Arm For ₹219 Cr", "2026-12-14"),
          f("https://cryptobriefing.com/nvidia-takes-stake-ltn-compute/", "Crypto Briefing", "Nvidia takes 14.04% stake in L&T-backed LTN Compute", "2026-12-14")],
         "El monto en dólares es una conversión aproximada; las fuentes abiertas sólo dan rupias."),
    nota("terawulf-bonos", "empresas",
         "TeraWulf sale a buscar US$ 5.250 millones en bonos para el centro de datos que le alquila a Anthropic",
         "Financiará tres edificios en Kentucky con un contrato de alquiler por 20 años.",
         [
             "TeraWulf anunció el lunes 14 que una subsidiaria ofrecerá US$ 5.250 millones en bonos garantizados con vencimiento en 2031, en una colocación privada para inversores institucionales. Lo recaudado financiará parte del campus Justified, en Hawesville, Kentucky: tres edificios de centros de datos alquilados a Anthropic por 20 años. Google respalda el alquiler hasta que Anthropic tenga calificación de grado de inversión. Tasa y monto final aún no se fijaron."
         ], "2026-12-14", 2,
         [f("https://letsdatascience.com/news/terawulf-reportedly-seeks-5bn-bond-for-anthropic-linked-kent-96b5ccd7", "Let's Data Science", "TeraWulf proposes $5.25bn notes offering for Anthropic-leased Kentucky data campus", "2026-12-14"),
          f("https://digg.com/world-business/jberifu3", "Digg", "Anthropic partner TeraWulf reportedly seeks $5 billion. Read the Google fine print.", "2026-12-04")],
         "Un resumen diario decía que Anthropic cubriría parte de los intereses por encima de 8,6%; ninguna fuente abierta lo confirma y no se publica."),
    nota("freebuff", "empresas",
         "Freebuff, el asistente de programación gratis que se paga con publicidad, consigue fondos",
         "Usa modelos abiertos de DeepSeek y pone los avisos arriba de la caja de texto.",
         [
             "Freebuff, una empresa de diez personas que estuvo cerca de cerrar, anunció el martes 15 una Serie A encabezada por Standard Capital, con Y Combinator y Vercel. TechCrunch la cifra en US$ 15 millones y SiliconANGLE en US$ 13,3 millones.",
             "Ofrece un chat y un agente de programación gratuitos que corren sobre los modelos abiertos DeepSeek V4 Flash y Pro y se financian con avisos. Dice tener más de un millón de usuarios registrados, unos 50.000 diarios y ingresos anualizados de unos US$ 7 millones."
         ], "2026-12-15", 2,
         [f("https://techcrunch.com/2026/12/15/freebuff-raises-15m-as-it-bets-ads-can-pay-for-free-ai-tools/", "TechCrunch", "Freebuff raises $15M as it bets ads can pay for free AI tools", "2026-12-15"),
          f("https://siliconangle.com/2026/12/15/after-almost-folding-freebuff-gets-a-second-lease-on-life-with-13-3m-in-funding/", "SiliconANGLE", "After almost folding, Freebuff gets a second lease on life with $13.3M in funding", "2026-12-15")],
         "Las fuentes no coinciden en el monto ni en los ingresos (US$ 7 millones según SiliconANGLE, US$ 7,5 millones según TechCrunch)."),
    nota("ai-clearing", "empresas",
         "AI Clearing levanta US$ 32 millones para vigilar obras de infraestructura con drones y satélites",
         "Varios de sus clientes más grandes invirtieron en la ronda.",
         [
             "AI Clearing, con sede en Austin, anunció el martes 15 una Serie B de US$ 32 millones encabezada por Future Energy Ventures. Su modelo Theo compara lo construido con los planos a partir de imágenes de drones, satélites y LiDAR, y el agente Clara responde consultas y arma informes. La empresa dice que su negocio en Estados Unidos creció unas siete veces en dos años."
         ], "2026-12-15", 2,
         [f("https://www.globenewswire.com/news-release/2026/12/15/3421795/0/en/ai-clearing-raises-32-million-series-b-to-scale-its-ai-native-platform-for-the-global-infrastructure-buildout.html", "GlobeNewswire (comunicado)", "AI Clearing Raises $32 Million Series B to Scale Its AI-Native Platform for the Global Infrastructure Buildout", "2026-12-15")],
         "Las cifras son de la propia empresa; no se informó la valuación.", dos=False),

    # ---------------- TECNOLOGÍA (página 4) ----------------
    nota("allstate-8k", "tecnologia",
         "Allstate admite ante la SEC que su apagón de noviembre fue por ciberataques hechos con IA",
         "La aseguradora sacó sistemas de línea durante días; dice que el impacto financiero no será significativo.",
         [
             "La aseguradora estadounidense Allstate informó el martes 15, en un formulario 8-K presentado ante la SEC, que desde el 18 de noviembre detectó períodos de actividad sospechosa en sus sistemas que ahora cree que fueron «ciberataques impulsados por inteligencia artificial». Para frenarlos desconectó aplicaciones y suspendió accesos, lo que interrumpió la atención a clientes, el soporte a agentes y la venta de pólizas nuevas.",
             "Los siniestros y el auxilio en ruta siguieron con planes de respaldo, y la empresa promete que ningún cliente perderá cobertura ni pagará recargos. La investigación sigue y todavía no conoce el alcance completo. Notificó a las autoridades y no espera un impacto material en sus resultados. El 7 de diciembre su director ejecutivo, Tom Wilson, había reconocido ante empleados que el apagón fue intencional, sin hablar de un ataque."
         ], "2026-12-15", 4,
         [f("https://www.sec.gov/Archives/edgar/data/0000899051/000089905126000166/all-20261215.htm", "SEC (Allstate, 8-K)", "Allstate Corp – Form 8-K", "2026-12-15"),
          f("https://pymnts.com/insurance/2026/allstate-ceo-says-weeklong-tech-outage-was-intentional", "PYMNTS", "Allstate CEO Says Weeklong Tech Outage Was Intentional", "2026-12-08")],
         "El 8-K no explica en qué consistió el uso de IA en los ataques ni quién los hizo."),
    nota("nemesiis-autohunt", "tecnologia",
         "Un programa automático rastrea servidores IIS sin parche y se propaga solo",
         "ESET lo llamó NemesIIS Autohunt; ataca la falla de .NET corregida el 8 de diciembre.",
         [
             "Investigadores de ESET describieron el martes 15 NemesIIS Autohunt, un programa malicioso que elige rangos de direcciones de 74 países, escanea los puertos 80 y 443 con 512 hilos y, cuando encuentra un servidor IIS con ASP.NET vulnerable a la falla CVE-2026-142748 (gravedad 9,8 sobre 10), lo infecta y se reporta a su central. Huntress ya contaba el 12 de diciembre al menos 3.395 servidores comprometidos en 3.066 organizaciones.",
             "Hay que instalar la actualización de .NET Framework del 8 de diciembre y la de emergencia de IIS del 10, reiniciar, revisar los servidores que estuvieron expuestos y cambiar las claves de ASP.NET."
         ], "2026-12-15", 3,
         [f("https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/", "BleepingComputer", "Hackers automate NemesIIS exploitation with self-spreading malware", "2026-12-15"),
          f("https://blog.qualys.com/vulnerabilities-threat-research/2026/12/15/december-2026-patch-tuesday-10-toxic-combinations", "Qualys", "December 2026 Patch Tuesday: 10 Toxic Combinations to Watch Out For", "2026-12-15")],
         "El origen chino es una sospecha de los investigadores por los mensajes en chino simplificado."),
    nota("trend-micro", "tecnologia",
         "Trend Micro confirma que le robaron contraseñas de su portal de socios por NemesIIS",
         "",
         [
             "La empresa de seguridad Trend Micro informó el martes 15 que desde un servidor IIS atacado se filtraron nombres, empresas, correos, usuarios y contraseñas de su portal de socios. Reseteó las claves afectadas y no detectó accesos indebidos. Quien use ese portal debe cambiar la contraseña donde la haya repetido."
         ], "2026-12-15", 2,
         [f("https://cybersecuritynews.com/trend-micro-data-breach/", "Cyber Security News", "Trend Micro Confirms Partner Portal Password Leak After Microsoft IIS NemesIIS Attack", "2026-12-15")],
         "No se informó cuántas cuentas fueron afectadas; BleepingComputer no se pudo abrir.", dos=False),
    nota("vite-falla", "tecnologia",
         "Atacan servidores de desarrollo Vite expuestos para robar claves de IA y de la nube",
         "La falla está corregida desde noviembre, pero sigue habiendo equipos abiertos a internet.",
         [
             "Una falla de Vite, la herramienta de desarrollo web, identificada como CVE-2026-140097, permite ejecutar código sin contraseña en servidores de desarrollo expuestos a internet, y ya se usa para instalar puertas traseras que buscan claves de servicios de IA y de la nube, llaves SSH y archivos «.env», según Help Net Security el martes 15. La agencia estadounidense CISA la sumó el 11 a su lista de fallas explotadas.",
             "Están corregidas las versiones 6.4.6, 7.3.8, 8.1.7, 8.2.5 y 8.3.7. Quien haya tenido un servidor de desarrollo abierto debe revisarlo aunque ya lo haya actualizado y cambiar las claves."
         ], "2026-12-15", 3,
         [f("https://www.helpnetsecurity.com/2026/12/15/cve-2026-140097-vite-dev-server-vulnerability-exploited/", "Help Net Security", "Exploited: Vite dev server vulnerability used to plant backdoors, grab AI and cloud credentials (CVE-2026-140097)", "2026-12-15")],
         "Sólo afecta a servidores expuestos a la red con la opción «host» o configuración equivalente.", dos=False),
    nota("kling-45", "tecnologia",
         "Kling 4.5 genera videos de hasta 45 segundos y suma un borrador barato en 480p",
         "",
         [
             "Kuaishou habilitó el lunes 14 para suscriptores la vista previa de Kling 4.5, que genera de 3 a 45 segundos de video por pedido, admite instrucciones de hasta 16.000 tokens y suma 18 idiomas para diálogos. Un modo borrador en 480p permite probar a menor costo antes del final en 1080p; no se publicó el precio."
         ], "2026-12-14", 2,
         [f("https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access", "Kling AI", "Kling 4.5 Preview is Now Live! Subscribers Get Early Access", "2026-12-14"),
          f("https://macaubusiness.com/kling-ai-launches-kling-4-5-preview-bringing-45-second-video-generation-and-cost-effective-draft-mode-to-creators/", "Macau Business (comunicado)", "Kling AI Launches Kling 4.5 Preview, Bringing 45-Second Video Generation and Cost-effective Draft Mode to Creators", "2026-12-14")],
         "Las dos fuentes difieren levemente en la lista de idiomas."),
    nota("motorola-razr", "tecnologia",
         "Motorola presentará su plegable tipo libro el 6 de enero en CES",
         "",
         [
             "Motorola anunció en X que su próximo Razr llega el 6 de enero de 2027, en CES. Sería un plegable con bisagra vertical, que se abre como un libro; las filtraciones, sin confirmar, hablan de unos US$ 1.700."
         ], "2026-12-15", 1,
         [f("https://engadget.com/2347408/motorola-plans-foldable-phone-launch-on-january-6-at-ces-2027", "Engadget", "Motorola plans foldable phone launch on January 6 at CES 2027", "2026-12-15")],
         "El nombre del modelo no está confirmado.", dos=False),
]

contenido = {
    "edicion": {"numero": 50, "fecha": "2026-12-16", "cierre": "2026-12-16T05:44:00-03:00", "lugar": "Villa Urquiza, Buenos Aires", "papel": "A4"},
    "finanzas": "@datos/finanzas.json",
    "clima": "@datos/clima.json",
    "portada": {
        "principal": principal,
        "secundarias": [
            {"titulo": "Copilot, 80 millones", "resumen": "Microsoft dijo en una reunión interna que su asistente superó los 80 millones de usuarios semanales en empresas, más del doble que hace un año.", "pagina": 2},
            {"titulo": "WhatsApp abierto a rivales", "resumen": "El regulador británico ordenó a Meta que mantenga los agentes de IA de terceros en WhatsApp mientras investiga si favorece a Muse.", "pagina": 2},
            {"titulo": "Matemática elemental", "resumen": "Terence Tao calificó de «sorprendentemente elemental» el contraejemplo de Claude al problema del subespacio invariante, que aún no tiene revisión de pares.", "pagina": 2},
            {"titulo": "Bancos con Anthropic", "resumen": "Al menos nueve firmas empezaron a cubrir la acción con recomendación de compra y precios objetivo de entre US$ 148 y US$ 175.", "pagina": 3},
            {"titulo": "Fireworks vale el doble", "resumen": "La empresa de infraestructura para modelos negocia una ronda a casi US$ 32.000 millones, 83% más que en julio, según The Information.", "pagina": 3},
            {"titulo": "Allstate y la IA", "resumen": "La aseguradora admitió ante la SEC que el apagón que sufrió desde el 18 de noviembre se debió a ciberataques hechos con IA.", "pagina": 4},
            {"titulo": "IIS: el ataque se automatiza", "resumen": "Un programa que se propaga solo busca servidores sin el parche de .NET del 8 de diciembre; ya hay más de 3.000 organizaciones afectadas.", "pagina": 4},
        ],
        "agenda": [
            {"cuando": "16 dic", "texto": "Naver podría lanzar su agente Bird en Corea del Sur."},
            {"cuando": "17 dic", "texto": "Accenture presenta resultados antes de la apertura."},
            {"cuando": "17 dic", "texto": "Micron y Nike presentan resultados después del cierre."},
            {"cuando": "21 dic", "texto": "Anthropic entra al índice Nasdaq-100."},
            {"cuando": "6 ene", "texto": "Motorola presenta su próximo Razr en CES 2027."},
            {"cuando": "25 ene", "texto": "Oracle paga un dividendo de US$ 0,50 por acción."},
        ],
        "llamadas": [
            {"etiqueta": "Claude Tips", "texto": "Las reglas firmes, en CLAUDE.md.", "pagina": 2},
            {"etiqueta": "Empresas", "texto": "Wall Street sale a recomendar Anthropic.", "pagina": 3},
            {"etiqueta": "Tecnología", "texto": "Allstate: el apagón fue un ataque con IA.", "pagina": 4},
            {"etiqueta": "Hoy", "texto": "30° y 19°, algo nublado; el jueves, 34° y tormentas.", "pagina": 4},
        ],
        "dato_del_dia": {"etiqueta": "La cifra del día", "titulo": "80 millones",
                          "texto": "Usuarios semanales de Copilot en empresas, según un directivo de Microsoft: más del doble que hace un año. Pagan más de 30 millones."},
    },
    "notas": notas,
    "claude_tip": {
        "titulo": "Pasá tus reglas firmes de la memoria automática a CLAUDE.md",
        "donde": "Claude Code (terminal)",
        "origen": "Visto en el registro de cambios de Claude Code 2.1.348",
        "texto": [
            "La versión 2.1.348 de Claude Code, del 15 de diciembre, cambió cómo se usa la memoria automática: el archivo MEMORY.md, donde Claude anota lo que aprende de cada proyecto, ya no se le presenta como instrucciones que debe cumplir al pie de la letra. El mismo cambio aconseja poner las reglas estrictas en CLAUDE.md.",
            "Si le pediste a Claude que «recuerde» cosas como «nunca toques la carpeta de producción», conviene mudarlas. CLAUDE.md lo escribís vos, se carga en cada sesión y se puede compartir con el equipo por git; la memoria automática queda para preferencias y contexto."
        ],
        "pasos": [
            "Actualizá con «claude update» y confirmá con «claude --version» que tenés la 2.1.348 o posterior.",
            "Escribí «/memory» y abrí la carpeta de memoria automática para revisar MEMORY.md.",
            "Copiá las reglas que tienen que cumplirse siempre al «CLAUDE.md» del proyecto, o a «~/.claude/CLAUDE.md» si valen para todos tus proyectos.",
            "Para algo que no puede fallar nunca, como bloquear un comando, usá un hook: CLAUDE.md sigue siendo contexto, no una traba."
        ],
        "fuentes": [
            f("https://code.claude.com/docs/en/memory", "Claude Code Docs", "How Claude remembers your project", "2026-12-15"),
        ],
    },
    "glosario": [
        {"termino": "Problema del subespacio invariante", "definicion": "Pregunta sobre si todo operador acotado de un espacio de Hilbert deja fijo algún subespacio cerrado no trivial.", "nota_relacionada": "subespacio-invariante"},
        {"termino": "Período de silencio (quiet period)", "definicion": "Plazo tras una salida a la bolsa en que los bancos colocadores no publican análisis.", "nota_relacionada": "anthropic-analistas"},
        {"termino": "Usuario activo semanal", "definicion": "Persona que usó un servicio al menos una vez en los últimos siete días; no implica que pague.", "nota_relacionada": "copilot-80m"},
    ],
    "fe_de_erratas": [],
}

dest = os.path.join(os.path.dirname(__file__), "..", "contenido.json")
with open(dest, "w", encoding="utf-8") as fh:
    json.dump(contenido, fh, ensure_ascii=False, indent=1)
for s in ("ia", "empresas", "tecnologia", "breve"):
    w = sum(len(" ".join(n["cuerpo"]).split()) + len(n["titulo"].split()) + len(n.get("bajada", "").split()) for n in notas if n["seccion"] == s)
    print(s, w)
print("principal", len(" ".join(principal["cuerpo"]).split()))
