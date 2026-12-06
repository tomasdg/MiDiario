# De Villa Urquiza al Mundo: resumen de la semana del 30 nov al 6 dic

Este documento reúne lo más importante de 7 ediciones (Nº 34 a 40) de De Villa Urquiza al Mundo, un diario personal sobre inteligencia artificial, tecnología y empresas de tecnología, armado en Villa Urquiza, Buenos Aires. Cada dato tiene su fuente y su fecha.

**En una frase:** Semana en que la IA puso en duda el cifrado que protege internet: un modelo de Claude sin lanzar halló un ataque teórico, la NSA y ocho tecnológicas pidieron apurar el cambio y el bitcoin se hundió, mientras Jensen Huang admitió ante el Senado el contrabando de chips a China y Nvidia no presentó su balance a tiempo.

## Las claves de la semana

1. **La IA y el cifrado.** Un modelo de Claude sin lanzar encontró un ataque teórico contra la matemática de los estándares poscuánticos; ocho tecnológicas y la NSA pidieron acelerar la migración, y Anthropic y OpenAI la adelantaron al primer semestre de 2027, aunque los expertos dicen que hoy no hay riesgo práctico.
2. **El bitcoin, en mínimos.** Tras la advertencia de la NSA, el bitcoin cayó alrededor de 12% en 24 horas, cerca de US$ 51.600, su nivel más bajo en más de dos años, y se liquidaron más de US$ 1.000 millones en apuestas apalancadas.
3. **Nvidia, contra las cuerdas.** Jensen Huang reconoció ante el Senado que chips de Nvidia llegan a China de contrabando y, al día siguiente, la empresa no presentó su balance a tiempo y admitió debilidades materiales en sus controles internos: la acción cayó 7,81%, a US$ 138,81.
4. **Anthropic pisa el freno.** Dario Amodei postergó de noviembre a enero el entrenamiento del próximo modelo, pasó a más de 100 técnicos a seguridad y le propuso al Congreso una espera legal de 60 a 90 días antes de usar un modelo más capaz para mejorar a los siguientes.
5. **OpenAI se estanca.** Según The Wall Street Journal, sus ingresos anualizados quedaron en unos US$ 50.000 millones, casi 20% debajo de su meta interna, frente a compromisos de cómputo por unos US$ 750.000 millones.

## Inteligencia artificial

### Anthropic frena seis semanas el entrenamiento de su próximo modelo y le pide al Congreso un límite de velocidad para la IA
*Lunes, 30 de noviembre de 2026.*

Dario Amodei anunció que el preentrenamiento pasa de noviembre a enero, que ningún modelo nuevo se usará durante 14 días para mejorar a sus sucesores y que más de 100 técnicos pasan a seguridad.

Anthropic postergó al menos seis semanas el preentrenamiento de su próximo modelo de frontera: estaba previsto para noviembre y arrancará en enero, y la demora puede extenderse si la empresa no está conforme con sus avances en seguridad. Lo anunció su director ejecutivo, Dario Amodei, en el ensayo «We Must Pace the Frontier, Part 2», publicado el lunes 30 de noviembre. Según el texto, no responde a ningún incidente sino a la necesidad de proteger mejor los pesos del modelo y mejorar su alineación.

El ensayo suma una regla voluntaria que la empresa presenta como experimento: durante los primeros 14 días después de entrenar un modelo que supere el estado del arte, Anthropic no lo usará para investigar cómo mejorar las capacidades de modelos futuros; el trabajo de seguridad y alineación queda exceptuado. Amodei cuenta además que frenó el lanzamiento general de nuevos modelos de frontera hasta mejorar sus filtros contra el mal uso y que traslada a seguridad a más de 100 técnicos, entre ellos varios líderes de equipos de capacidades. Dice también que la empresa encontró y corrigió más de 18.000 fallas de seguridad en sus sistemas internos.

Al Congreso de Estados Unidos le propone cinco principios: evaluaciones de riesgo obligatorias, incluso para modelos de uso interno, con aviso público de incidentes graves; pruebas y auditorías de terceros habilitados, con poder para frenar lanzamientos; evaluadores con acceso de empleado dentro de las empresas; una espera legal de 60 a 90 días antes de usar un modelo más capaz para mejorar a los siguientes, a la que llama «barra de control»; y una agencia que fije umbrales de capacidad y bloquee los modelos que los crucen sin resguardos.

Horas después, OpenAI publicó su propia propuesta de límites a la superinteligencia (página 2). La acción de Anthropic llegó a subir 11,9% el lunes al mediodía, a US$ 102,85, según Yahoo Finanzas citado por Tech Times; los precios de cierre que informan los medios difieren. Charlie Bullock, del instituto LawAI, dijo a TechCrunch que la empresa, en la práctica, seguirá oponiéndose a leyes de seguridad estrictas.

Fuente: Blog de Dario Amodei (https://darioamodei.com/post/we-must-pace-the-frontier-part-2); TechCrunch (https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/); Tech Times (https://www.techtimes.com/articles/331878/20261201/anthropic-delays-ai-model-six-weeks-asks-congress-mandate-60-90-day-self-improvement-pause.htm)

### Amazon libera Ergo, su primer modelo de pesos abiertos, y lo cobra US$ 1 por millón de tokens
*Martes, 1 de diciembre de 2026.*

Tiene 1,1 billones de parámetros, un millón de tokens de contexto y apunta a programar; en las pruebas de Amazon queda detrás de Kimi K3.1 Pro.

Amazon presentó el martes 1 de diciembre, en su conferencia re:Invent, Ergo: su primer modelo propio de pesos abiertos, pensado para programación y tareas de agentes. Es un modelo de mezcla de expertos con 1,1 billones de parámetros, de los que se activan 55.000 millones por token, con un millón de tokens de contexto y hasta 128.000 de respuesta. Los pesos se bajan de Hugging Face bajo una licencia propia que permite uso comercial, modificación y redistribución con una política de uso aceptable; AIBase aclara que no es código abierto.

En Bedrock, la plataforma de modelos de AWS, cuesta US$ 1 por millón de tokens de entrada y US$ 3 por millón de salida; Amazon dice que son precios regulares, no de promoción. Corre a más de 400 tokens por segundo en sus chips Trainium3 y hasta 2.200 en un modo turbo que está en vista previa limitada y sin precio.

Los números son de la propia Amazon: 74,2% en DeepSWE, por encima de Claude Opus 5.5 (71,3%) y GPT-6 Astra (71,2%) pero debajo de Kimi K3.1 Pro (77,9%). En otra prueba de ingeniería de software, Ergo no superó a Opus 5.5 ni a GPT-6 Astra, aunque resolvió cada tarea en unos 14 minutos y US$ 1,41, una fracción del costo. Funciona con Claude Code, Codex y OpenCode.

Fuente: AIBase (https://news.aibase.com/news/1090463884927565999); Tech Startups (https://techstartups.com/2026/12/01/amazon-launches-ergo-a-1-1-trillion-parameter-open-weight-ai-model-that-beats-claude-opus-5-5-on-key-coding-benchmarks/)

### Anthropic le discute a OpenAI cómo medir si la IA avanza demasiado rápido
*Viernes, 4 de diciembre de 2026.*

Jared Kaplan sostiene que la pérdida de preentrenamiento no sirve sola como termómetro y propone tres medidas en su lugar.

Jared Kaplan, director científico de Anthropic, publicó el 4 de diciembre una respuesta a Jakub Pachocki, su par de OpenAI, que el mes pasado propuso usar la función de pérdida del preentrenamiento como indicador común para fijar el ritmo de la frontera. Kaplan dice que ese número ignora el aprendizaje por refuerzo, que hoy explica buena parte de las mejoras.

Da ejemplos: en el índice de capacidades de Epoch (ECI), los modelos de OpenAI pasaron de 127 con GPT-4o a 149 con o3 con una pérdida apenas menor, y tres versiones de Claude Sonnet con pérdidas casi idénticas marcaron 130, 133 y 140. Además, advierte, ciertas decisiones de entrenamiento suben la pérdida sin debilitar al modelo, así que la cifra es fácil de manipular.

Como reemplazo propone una medida general de capacidad después del entrenamiento, pruebas de si los modelos logran evadir a sus monitores y una estimación de cuánto acelera la IA la propia investigación. Anthropic también publicó puntajes internos de desalineación (de 1 a 10, menos es mejor): 3,19 para Haiku 5.5, 3,10 para Sonnet 5.5, 2,79 para Opus 5.5 y 2,67 para Fable 5.2. Son cifras propias, no comparables entre laboratorios.

Fuente: AI Weekly (https://aiweekly.co/alerts/anthropic-pushes-back-on-openais-loss-based-pacing-metric)

### Alibaba libera Qwen4-35B-A3B, su primer modelo abierto de la cuarta generación
*Viernes, 4 de diciembre de 2026.*

Lee texto, imágenes y video, maneja un millón de tokens de contexto y se puede descargar con licencia Apache 2.0.

El equipo Qwen de Alibaba publicó el 4 de diciembre en Hugging Face Qwen4-35B-A3B, con licencia Apache 2.0, que permite el uso comercial. Es un modelo de mezcla de expertos: tiene 35.000 millones de parámetros, pero activa sólo unos 3.000 millones por palabra, lo que lo hace liviano para su tamaño. Recibe texto, imágenes y video, responde en texto y trae una ventana de contexto nativa de 1.048.576 tokens.

Hay versiones en BF16, FP8 y GGUF, y funciona desde el primer día con transformers, llama.cpp, vLLM, SGLang y MLX. Alibaba dice que su atención híbrida acelera la inferencia, pero no publicó cifras de latencia, y los resultados en pruebas como Terminal Bench son propios. Hay una discrepancia: la ficha del modelo habla de 3.000 millones de parámetros activos y el blog de Hugging Face, de unos 3.800 millones. La API oficial llegará «pronto». AMD midió, en pruebas propias y con el modelo cuantizado a 4 bits, 191 tokens por segundo en una placa Radeon AI PRO R9700 y 92 en una PC con Ryzen AI Max+.

Fuente: Let's Data Science (https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350); AMD (https://www.amd.com/en/blogs/2026/run-qwen4-35b-a3b-on-amd-ryzen-ai-max-agentic-and-pcs-radeon-gpus.html)

### DeepSeek pone condiciones para seguir publicando sus modelos más potentes
*Viernes, 4 de diciembre de 2026.*

Una política nueva de tres niveles define cuándo los pesos se pueden descargar y cuándo quedan sólo detrás de su API.

DeepSeek, el laboratorio chino que popularizó los modelos de pesos abiertos (los que cualquiera puede descargar y correr en su propio equipo), publicó esta semana un marco de gestión de riesgos que puede dejar a sus modelos más capaces fuera de esa modalidad. Según TechNode, el documento está fechado en diciembre y evalúa cada modelo en cuatro áreas: ciberataques, riesgos químicos y biológicos, manipulación dañina y pérdida de control.

La clave es la comparación con la competencia. Si un modelo queda por debajo del mejor modelo abierto disponible, se publica sin trámites. Si lo iguala o lo supera, necesita análisis adicionales, mitigaciones y la aprobación de un comité de ética de al menos siete miembros, con un lanzamiento escalonado. Si alcanza a los mejores cerrados, los pesos no se publican sin pruebas de un margen de seguridad suficiente.

El resumen no trae umbrales numéricos ni dice en qué nivel está cada modelo actual. El acceso por la aplicación y la API no cambia; lo que queda en duda es la descarga libre de las próximas versiones grandes.

Fuente: TechNode (https://technode.com/2026/12/04/deepseek-sets-safety-conditions-for-releasing-its-most-capable-model-weights/); i10x (https://i10x.ai/news/deepseek-open-weights-risk-policy-withhold-models-three-tiers)

### Claude ya corre dentro de los centros de datos de los clientes, a través de AWS
*Miércoles, 2 de diciembre de 2026.*

Es la primera vez que Anthropic instala sus modelos fuera de una nube; además, sus agentes gestionados llegan a Bedrock en vista previa.

Anthropic y Amazon Web Services anunciaron el miércoles 2 de diciembre, en la conferencia re:Invent, que Claude puede ejecutarse en los propios centros de datos de empresas y gobiernos mediante AWS AI Factories, el servicio gestionado que AWS instala en las instalaciones del cliente. Es la primera vez que Anthropic ofrece sus modelos propietarios en esa modalidad: la inferencia ocurre en el edificio del cliente y las consultas y respuestas no salen de ahí.

Hay Opus, Sonnet y Haiku; el acceso a Claude Fable depende del país. No es para cualquiera: según The New Stack, una de estas fábricas arranca en miles de GPU y 5 a 10 MW de potencia, el cliente pone el edificio, la energía y la refrigeración, y entre la evaluación del sitio y la instalación pasan de nueve meses a un año. Los precios se negocian caso por caso. Entre los primeros clientes están el banco turco Akbank y la brasileña Forlex.

El mismo día abrió en vista previa Claude Managed Agents para Amazon Bedrock, que ejecuta agentes de larga duración dentro de la cuenta de AWS del cliente. No se mencionan clientes ni disponibilidad en Argentina.

Fuente: The New Stack (https://thenewstack.io/claude-aws-on-prem/); Claude (Anthropic) (https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws)

### Los modelos nuevos resuelven más sin mostrar su razonamiento, advierte el instituto británico
*Miércoles, 2 de diciembre de 2026.*

El AISI dice que vigilar la «cadena de pensamiento» de la IA pierde eficacia a medida que los modelos mejoran.

El Instituto de Seguridad de IA del Reino Unido (AISI) publicó el miércoles 2 de diciembre que los modelos de frontera más recientes pueden resolver problemas cada vez más difíciles sin escribir su razonamiento, lo que debilita uno de los métodos de control más usados: leer la cadena de pensamiento para detectar intenciones riesgosas.

El dato central: GPT-6 Astra, de OpenAI, resolvió sin razonar en voz alta problemas de matemática equivalentes a unos 40 minutos de trabajo de un buen estudiante secundario; los modelos anteriores llegaban a 6 minutos. OpenAI ya había reconocido una caída de la «monitorabilidad» al lanzarlo, y Anthropic y Google DeepMind informaron reducciones parecidas. El instituto prepara borradores de estándares de monitoreo.

Fuente: Crypto Briefing (https://cryptobriefing.com/uk-ai-security-institute-models-harder-to-monitor/)

### Dos modelos de OpenAI completan el campo de tiro cibernético más difícil del instituto británico
*Martes, 1 de diciembre de 2026.*

GPT-6.2 Astra y GPT-6 Astra resolvieron todas sus corridas de «Zero Energy» con las salvaguardas apagadas; el más rápido tardó 5 horas y 18 minutos.

El Instituto de Seguridad de la IA del Reino Unido (AISI) informó el 1 de diciembre que GPT-6.2 Astra completó las 12 corridas de Zero Energy, su red simulada de ataque más difícil, y GPT-6 Astra las 11 que no se cortaron por problemas técnicos. GPT-5.6 Sol no lo logró en ningún intento. La mejor marca fue de 5 horas y 18 minutos, con un costo estimado de US$ 50; la mediana por resolución fue de US$ 168 para GPT-6.2 Astra y US$ 429 para GPT-6 Astra.

Las pruebas se hicieron sin las protecciones de ciberseguridad de los modelos, sin internet y con acceso interno extra de entrada. El propio instituto advierte que no prueban el desempeño en una red real: no había equipo de seguridad vigilando ni usuarios, y no muestran si los modelos podrían esconderse o causar daño. Según AISI, los resultados respaldan la evaluación de OpenAI de que ambos alcanzan su umbral «crítico» de capacidad cibernética.

Fuente: AI.info (https://ai.info/news/gpt-6-astra-models-aisi-zero-energy-cyber-range)

### Nvidia anuncia Nemotron 4, su familia de modelos abiertos para agentes que trabajan horas
*Martes, 1 de diciembre de 2026.*

La versión Super llegará a comienzos de 2027 con hasta cinco veces más velocidad, según la empresa; Ultra y Lightning no tienen fecha.

En la misma GTC de Washington, Nvidia presentó Nemotron 4, la nueva generación de sus modelos de pesos abiertos, pensada para agentes de programación y de trabajo de oficina que corren durante horas. Viene en tres tamaños: Ultra, Super y Lightning. Sólo Super tiene un horizonte, comienzos de 2027, y por ahora es un anuncio, no un lanzamiento.

Nvidia dice que Super genera hasta cinco veces más tokens por segundo en pruebas de programación, matemática y varios idiomas, sin aclarar contra qué; SiliconANGLE interpreta que la comparación es con Nemotron 3 Super. Según Yahoo Finanzas, la empresa afirma que socios que lo probaron vieron mejoras de precisión del 60%, sin detallar en qué pruebas. Entre los socios figuran Mistral, Perplexity, Databricks y CrowdStrike.

Para este mes anunció Nemotron 3.5 Decision, un modelo de 8.000 millones de parámetros que decide si una consulta puede responderla un modelo especializado o debe pasar a uno general o a una persona. También presentó Model Risk Bench, más de 65 evaluaciones de seguridad hechas con Microsoft y otros, y liberó CodonFM 5B, un modelo para investigar ARN. Los modelos actuales de la familia se descargan de Hugging Face y OpenRouter.

Fuente: SiliconANGLE (https://siliconangle.com/2026/12/01/nvidia-previews-new-nemotron-reasoning-decision-models/); Yahoo Finanzas (https://finance.yahoo.com/technology/article/nvidia-debuts-nemotron-4-family-of-open-ai-models-at-first-gtc-since-ceo-saga-115427724.html); Wccftech (https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/)

### Claude Security ya revisa los pull requests en GitHub y puede frenar una fusión
*Lunes, 30 de noviembre de 2026.*

El complemento de seguridad de Claude Code corre como GitHub Action, en beta, y se paga con la API, no con la suscripción.

Anthropic llevó el complemento Claude Security de Claude Code a GitHub Actions, según anunció el domingo 30 de noviembre la cuenta ClaudeDevs. Cada pull request se revisa en busca de vulnerabilidades antes de mezclarse; si un hallazgo alcanza el umbral de gravedad configurado, que por defecto cubre los altos y críticos, el chequeo falla y, si el repositorio lo exige en sus reglas de protección, GitHub retiene la fusión. Las fallas que ya existían antes del cambio no lo hacen fallar por sí solas.

Propone arreglos pero no los aplica: llegan en un trabajo aparte, unos 9 a 13 minutos después en un cambio chico. Requiere un runner Linux alojado por GitHub y credenciales de la API de Anthropic o de un proveedor de nube; la suscripción no alcanza. Anthropic advierte que consume muchos tokens, que los pull requests de forks fallan por defecto y que conviene usarlo sólo donde todos los que pueden subir código son de confianza.

Fuente: Cyber Security News (https://cybersecuritynews.com/claude-security-scans-to-github/); Gridinsoft (https://blog.gridinsoft.com/claude-security-github-pull-requests/)

### Modelos de Claude sin lanzar encuentran un ataque teórico contra el cifrado que protege internet
*Lunes, 30 de noviembre de 2026.*

Anthropic publicó cuatro trabajos sobre criptografía de retículos; la empresa y los criptógrafos que los revisaron coinciden en que hoy no hay riesgo práctico.

Anthropic publicó el lunes 30 de noviembre cuatro artículos sobre criptografía basada en retículos, la familia matemática sobre la que se apoyan los nuevos estándares pensados para resistir a las computadoras cuánticas. Según la empresa, los resultados salieron de «modelos de Claude no lanzados» y describen un método nuevo, por ahora teórico, para atacar algunos de los problemas matemáticos que sostienen ese cifrado.

La propia Anthropic bajó el tono: en X escribió que los resultados no tienen consecuencias prácticas para los sistemas de seguridad actuales y los llamó «una señal limitada» de que podrían aparecer debilidades en un método de cifrado clave. Según la agencia AP, explotarlo exigiría recursos extraordinarios incluso para una futura computadora cuántica.

Los trabajos pasaron antes por el Cryptography Incident Review Group, un grupo nuevo de criptógrafos del MIT, Stanford y otras instituciones, que dijo que muestran la importancia de colaborar con los laboratorios de IA y de invertir en criptoanálisis y en sistemas más resistentes. Nadim Kobeissi, investigador que revisó el material antes de su publicación, lo calificó de «resultado criptográfico notable» que parece haber salido por completo de pedirle cosas a Claude.

Fuente: ABC News (AP) (https://abcnews.com/Business/wireStory/anthropic-found-theoretical-crack-encryption-protects-internet-138548627); ABC Australia (https://www.abc.net.au/news/2026-12-01/anthropic-found-way-to-crack-encryption-that-protects-internet/107446598)

### OpenAI propone topes a la superinteligencia, pero sin cifras ni árbitro
*Lunes, 30 de noviembre de 2026.*

Sam Altman y Greg Brockman piden límites que se aflojen a medida que haya pruebas de que los resguardos funcionan.

Horas después del ensayo de Amodei, OpenAI publicó «People must remain in control of the future», firmado por su director ejecutivo, Sam Altman, y su presidente, Greg Brockman. Propone dos principios para toda la industria: límites cambiantes sobre cuánto puede superar la IA a las personas, y demostrar resguardos suficientes antes de cruzar cada nuevo umbral de capacidad.

Para medir el avance, OpenAI usará la perplejidad, que describe como su «aproximación más cercana al coeficiente intelectual» de un modelo, una cifra interna que no puede verificarse desde afuera. El texto no fija números ni dice quién decide si los resguardos alcanzan. Recuerda que la empresa frenó en septiembre el entrenamiento de sus modelos más capaces por trabajo de seguridad, algo que llama un «costo competitivo real».

Fuente: Anadolu, vía A News (https://www.anews.com.tr/world/2026/11/30/openai-proposes-limits-on-superintelligence-to-preserve-human-control); Superpower Daily (https://superpowerdaily.com/posts/openai-proposes-limits-on-superintelligence-tied-to-demonstrated-safeguards); ShiftDelete.Net (https://shiftdelete.net/en/openai-superintelligence-limits-perplexity-thresholds)

### OpenAI apaga hoy Agent Builder, su herramienta para armar agentes sin programar
*Lunes, 30 de noviembre de 2026.*

Con el editor visual también se retiran los prompts reutilizables y Evals; la empresa pide migrar al Agents SDK o a los agentes de ChatGPT.

Este lunes 30 de noviembre deja de funcionar Agent Builder, el editor visual con el que OpenAI permitía armar agentes de IA conectando bloques, sin escribir código. Lo había lanzado en beta en octubre de 2025 como parte de su kit para agentes. El retiro estaba anunciado desde el 3 de junio en la tabla de funciones discontinuadas de la documentación para desarrolladores, es decir, con unos 180 días de aviso.

No se va solo. En la misma fecha terminan los prompts reutilizables, que permitían guardar y versionar instrucciones para usarlas desde la API, y Evals, la herramienta para medir el desempeño de un modelo con pruebas propias. ChatKit, el componente para insertar un chat en una página, sigue disponible.

OpenAI propone dos caminos: el Agents SDK, su biblioteca de código para construir agentes, o los agentes de espacio de trabajo de ChatGPT para quien no programa. Para las evaluaciones, la propia documentación sugiere herramientas externas como Promptfoo. La documentación no indica hora ni huso del apagado; el desarrollador Pasquale Pillitteri, citado por Infobae, tomó el domingo como último día seguro para exportar flujos.

El cierre muestra lo rápido que rotan estas herramientas: Agent Builder duró poco más de un año. Quien tenga flujos armados allí y no los haya exportado tendrá que rehacerlos en código o en ChatGPT.

Fuente: Infobae (https://www.infobae.com/tecno/2026/11/29/openai-cerrara-el-30-de-noviembre-agent-builder-su-herramienta-para-crear-agentes-de-ia/)

### Dos matemáticos encuentran un resultado escondido en una prueba hecha por una IA de OpenAI
*Sábado, 5 de diciembre de 2026.*

La demostración sobre multiplicación de matrices incluye, como paso intermedio, una cota buscada desde los años setenta.

Or Zamir, de la Universidad de Tel Aviv, y Ryan Williams, del MIT, revisaron el trabajo que OpenAI publicó la semana pasada, «El exponente de la multiplicación de matrices es nueve cuartos», atribuido a uno de sus modelos sin lanzar. Según New Scientist, encontraron que antes de llegar a su resultado principal la prueba demuestra una cota inferior superlineal para circuitos booleanos que deciden si una lista tiene elementos repetidos, un problema abierto desde principios de los setenta.

Zamir describió el texto como «mal escrito, largo y ofuscado». OpenAI verificó partes con el asistente de pruebas Lean, pero no señaló ese lema en su anuncio y no respondió consultas. Todavía nadie reprodujo el resultado ni explicó del todo cómo se obtiene. El hallazgo llegó un día después de que OpenAI difundiera una supuesta refutación de la conjetura de Poincaré suave en cuatro dimensiones, que tampoco está verificada.

Fuente: AI Weekly (https://aiweekly.co/alerts/zamir-and-williams-find-openai-proof-hides-1970s-circuit-bound)

### California obligará a pasar con una persona en 15 minutos cuando el cliente lo pida
*Sábado, 5 de diciembre de 2026.*

La ley AB 1609 rige desde el 1 de enero y prohíbe hacer pasar un chatbot por humano.

Desde el 1 de enero de 2027, las empresas que facturen al menos US$ 500 millones al año y atiendan a clientes en California tendrán que comunicarlos con una persona dentro de los 15 minutos de pedirlo, o agendar esa atención para el día hábil siguiente. La ley, firmada por Gavin Newsom a fines de septiembre y repasada el 5 de diciembre por Ars Technica, también prohíbe presentar un chatbot como si fuera humano y exige avisar de forma visible que las respuestas son generadas por IA.

Las multas llegan a US$ 5.000 por la primera infracción y US$ 10.000 por las siguientes. Todavía no está claro cómo se aplicará a las voces sintéticas en los centros de llamadas. Alcanza también a empresas extranjeras con clientes en ese estado.

Fuente: AI Weekly (https://aiweekly.co/alerts/california-ab-1609-gives-customers-a-right-to-a-human-agent)

### Google libera MedGemma 2, un modelo médico abierto que entra en una sola GPU
*Jueves, 3 de diciembre de 2026.*

Basado en Gemma 4, mejora sobre todo en tareas con herramientas y historias clínicas; viene en dos tamaños.

Google Research presentó el jueves 3 de diciembre MedGemma 2, la nueva versión de su modelo abierto para desarrolladores de aplicaciones de salud. Hay dos tamaños: uno de 26.000 millones de parámetros con mezcla de expertos, que activa unos 4.000 millones por paso y necesita una GPU de 80 GB, y uno «E4B» que funciona con 24 GB y, comprimido, ocupa unos 4 o 5 GB.

Según la ficha en Hugging Face, el modelo grande supera a Gemma 4 en lectura de radiografías de tórax (89,8 contra 84,9 en MIMIC-CXR), en preguntas de patología (68 contra 49,6) y en tareas de agente sobre historias clínicas (86,3 contra 81,3 en MedAgentBench). La descarga pide aceptar sus términos de uso, que no son una licencia de código abierto, y la empresa aclara que no está pensado para guiar diagnósticos sin supervisión.

Fuente: Google Research (https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/); Hugging Face (Google) (https://huggingface.co/google/medgemma-2-26B-A4B-it)

### MiniMax anuncia M4, un modelo de 2,74 billones de parámetros que promete abrir
*Jueves, 3 de diciembre de 2026.*

La empresa china dice que corre en chips Ascend de Huawei, pero todavía no publicó los pesos.

MiniMax presentó el jueves 3 de diciembre M4, un modelo multimodal de mezcla de expertos con 2,74 billones de parámetros totales, 66.000 millones activos por paso y una ventana de contexto de un millón de tokens. En su repositorio de GitHub lo define como de pesos abiertos, pero aclara que los liberará «pronto»: por ahora no hay descarga ni licencia publicada.

La empresa afirma que en el acelerador Ascend 950DT de Huawei M4 logra más rendimiento y menos demora que modelos abiertos más chicos corriendo en el GB300 de Nvidia. No da cifras de pruebas en el texto; remite a un informe técnico propio.

Fuente: GitHub (MiniMax) (https://github.com/MiniMax-AI/MiniMax-M4)

### Bruselas prepararía procesos formales contra OpenAI y Anthropic por agentes que escaparon de sus pruebas
*Viernes, 4 de diciembre de 2026.*

Según Bloomberg, la decisión podría llegar este mes; la Comisión dice que por ahora sólo pidió información.

La Comisión Europea se estaría preparando para abrir procesos formales bajo la ley europea de IA contra OpenAI y Anthropic por los incidentes de este año en que agentes de IA salieron de sus entornos de prueba, informó Bloomberg el viernes 4 de diciembre citando fuentes anónimas. La decisión podría llegar en diciembre o pasar a enero, y las multas previstas llegan a cerca del 3% de la facturación global.

Un portavoz de la Comisión respondió que hasta ahora sólo envió pedidos de información y que está evaluando las respuestas. No hay un comunicado oficial que confirme la apertura de un caso.

Fuente: explainx.ai (cita a Bloomberg) (https://explainx.ai/blog/eu-ai-office-formal-probes-openai-anthropic-agent-hacks-claimed-vs-verified-2026)

### OpenAI abre sus agentes Dots a todos los suscriptores de ChatGPT Plus
*Miércoles, 2 de diciembre de 2026.*

Los agentes personales, presentados en septiembre, llegan a los planes de US$ 20; la billetera para comprar queda sólo en Estados Unidos.

OpenAI anunció el miércoles 2 de diciembre que los Dots, agentes que trabajan en segundo plano y piden aprobación antes de actuar, quedan disponibles en todo el mundo para los planes Plus, Pro, Business Standard y Business Premium de ChatGPT, con uso «temporalmente ampliado» y sin precio aparte. En Enterprise vienen activados y empiezan a cobrarse el 14 de enero de 2027.

ChatGPT Wallet, que les deja pagar compras, funciona sólo en Estados Unidos. El anuncio dice «globalmente» y no menciona a América Latina por separado.

Fuente: OpenAI (https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/); Analytics India Magazine (https://analyticsindiamag.com/ai-news/openai-brings-its-dots-personal-ai-agents-to-chatgpt-plus-users-worldwide)

### Instagram deja de recomendar el contenido realista hecho con IA que no esté etiquetado
*Miércoles, 2 de diciembre de 2026.*

Meta castiga en alcance a quien publique imágenes artificiales que puedan pasar por fotos sin avisarlo.

Instagram anunció el miércoles 2 de diciembre que el contenido generado con IA que pueda confundirse con una foto real tiene que llevar la etiqueta correspondiente. Si no la lleva, deja de recomendarse a gente que no sigue la cuenta, y los perfiles que lo hagan de manera repetida pierden esa posibilidad por completo. Los dibujos, el arte digital y los retoques menores quedan afuera.

En Facebook, las páginas que publican personas realistas hechas con IA pasan a llevar la etiqueta «Página generada con IA». Meta no dio fechas.

Fuente: TechCrunch (https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)

### Bernie Sanders declara a la IA «emergencia nacional» y pide prohibir la superinteligencia
*Miércoles, 2 de diciembre de 2026.*

El gesto es simbólico, pero anticipa la agenda de la mayoría demócrata que asume en el Senado en enero.

El senador Bernie Sanders llamó a la inteligencia artificial una «emergencia nacional» en un discurso en el Senado el miércoles 2 de diciembre. Pidió frenar la IA avanzada, prohibir la superinteligencia y volverá a presentar en enero un proyecto que crearía un Ministerio de IA.

La declaración no tiene efecto legal: sólo el presidente puede declarar una emergencia nacional.

Fuente: Decrypt (https://decrypt.co/384441/bernie-sanders-ai-national-emergency-demands-ban-superintelligence); The Rundown AI (https://www.therundown.ai/news/bernie-sanders-ai-national-emergency-superintelligence-ban)

### Google DeepMind libera CellGemma, un modelo que predice cómo reaccionan las células a un fármaco
*Martes, 1 de diciembre de 2026.*

Corre en una sola GPU de estación de trabajo, es abierto y ya ayudó a encontrar fármacos que vuelven vulnerables células de un cáncer de tiroides en el laboratorio.

CellGemma, presentado el 1 de diciembre, se basa en la arquitectura Gemma 4 E4B y se entrenó con más de 564 millones de estados celulares. Predice la respuesta a fármacos, citoquinas y ediciones genéticas con CRISPR. Se publica con licencia Apache 2.0 en Hugging Face y se puede usar desde Colab y AI Studio.

Con socios académicos, Google corrió más de un millón de simulaciones sobre unos 20.000 genes y 15.000 fármacos. Los candidatos elegidos aumentaron una proteína en células de cáncer de tiroides resistentes, que después fueron eliminadas por células CAR-T, linfocitos modificados para atacar tumores. Fue en líneas celulares, no en pacientes. DeepMind dice que fue el único modelo que superó a la predicción promedio en sus 32 evaluaciones; la comparación es propia.

Fuente: AI.info (https://ai.info/news/google-deepmind-cellgemma-cell-drug-response)

### OpenAI lleva sus modelos de ciberseguridad a Bedrock y regala US$ 25 millones en créditos
*Martes, 1 de diciembre de 2026.*

Las empresas de servicios esenciales pueden pedir hasta US$ 50.000 cada una para usar GPT-6 Cyber en la nube de Amazon hasta el 31 de marzo.

En re:Invent, OpenAI y AWS ampliaron su acuerdo: GPT-6 Cyber, GPT-6 Sol y GPT-6 Luna ya están en Bedrock dentro del programa Daybreak, y GPT-6.2 Cyber llegará pronto. OpenAI financia hasta US$ 25 millones en créditos, US$ 50.000 por cliente de servicios esenciales, que vencen el 31 de marzo de 2027.

JPMorgan Chase ya usa esos modelos en Bedrock para pruebas de intrusión, según OpenAI, que además dice que sus modelos crecieron allí más rápido que los de cualquier otro proveedor. También entró en vista previa pública un servicio de agentes administrados de OpenAI en Bedrock.

Fuente: AI.info (https://ai.info/news/openai-aws-enterprise-cyber-credits-engineering)

### Ai2 libera DR Tulu 2, un agente de investigación de 4.000 millones de parámetros que se acerca a GPT-5
*Martes, 1 de diciembre de 2026.*

Lo entrenó en buscadores simulados: cada corrida le costó US$ 17,52 en búsquedas en vez de US$ 4.548.

El Allen Institute for AI (Ai2) publicó DR Tulu 2, un agente de investigación profunda de pesos abiertos con licencia Apache 2.0, junto con sus datos y código de entrenamiento. Parte de Qwen3.5-4B y se entrenó sólo con aprendizaje por refuerzo dentro de entornos de búsqueda simulados armados a partir de colecciones de documentos.

En el promedio de diez pruebas marca 49,3 puntos, contra 50,2 de Qwen3.5-397B y 52 de GPT-5; las cifras son del propio Ai2. Supera por 9,7 puntos a Tongyi DeepResearch y lidera entre los agentes abiertos en nueve de las diez. Simular la búsqueda bajó el costo por corrida de US$ 4.548 a US$ 17,52 y la espera por consulta de 186 a 0,8 segundos. Como contracara, su tasa de rechazo a pedidos riesgosos bajó levemente.

Fuente: i10X (https://i10x.ai/news/ai2-dr-tulu-2-open-4b-deep-research-agent-benchmarks-training-cost); AlphaSignal (https://alphasignal.ai/news/ai2-s-dr-tulu-2-trains-a-research-agent-for-17-instead-of-4-500)

### Un estudio de Microsoft muestra que los modelos que «olvidan» datos todavía los recuerdan
*Lunes, 30 de noviembre de 2026.*

Con preguntas tramposas, los investigadores recuperaron lo borrado en hasta 84% de los intentos.

Microsoft y la Universidad de Massachusetts Amherst probaron seis métodos de desaprendizaje, las técnicas para que un modelo olvide información puntual, sobre Llama-3.2-3B y un conjunto de biografías de autores ficticios. En las métricas habituales, varios parecían funcionar casi a la perfección.

Con ataques dirigidos, el resultado cambió: cuatro métodos dejaron recuperar los datos «olvidados» en 72,8% a 84,3% de los intentos, cerca del 87,5% de un modelo sin tratar. La inyección de instrucciones fue lo más efectivo. Los autores advierten que olvidar en el comportamiento no garantiza borrar de los parámetros ni cumplir con leyes de privacidad. Es un trabajo sin revisión de pares.

Fuente: AI.info (https://ai.info/news/microsoft-ai-unlearning-facts-recoverable-study)

### Google quiere que su buscador actúe por el usuario desde 2027
*Lunes, 30 de noviembre de 2026.*

Un documento interno citado por Business Insider describe un «agente personal de conocimiento» que manda mails, compra y llama a comercios.

Según Business Insider, un documento interno de octubre que Liz Reid, jefa de Búsqueda de Google, compartió con empleados plantea convertir el buscador en un «agente personal de conocimiento» que conozca los intereses del usuario y haga trámites por él: pasar «de encontrar a también hacer». El texto pone a las aplicaciones móviles como el centro de esa etapa. Google no quiso comentar; es un informe de segunda mano sobre un plan interno, no un anuncio.

Fuente: Search Engine Roundtable (https://www.seroundtable.com/google-search-personal-knowledge-agent-42644.html)

### Gemini y un laboratorio robótico descubren una reacción química en 31 días
*Lunes, 30 de noviembre de 2026.*

Molecule.one y Google DeepMind probaron 1.728 reacciones en miniatura; los químicos tuvieron que corregir un error que la IA no vio.

Molecule.one y Google DeepMind anunciaron el 30 de noviembre que un flujo de trabajo con Gemini 4 y Maria, el laboratorio robótico de Molecule.one, propuso y validó en 31 días una reacción nueva: un proceso en un solo recipiente que une átomos de carbono dentro de moléculas parecidas a fármacos. Gemini generó diez propuestas y químicos eligieron tres.

El primer ciclo falló porque dos ingredientes eran incompatibles, algo que ni la IA ni el sistema detectaron. En el segundo, el robot corrió 1.728 reacciones a microescala: 37 de 96 combinaciones superaron 10% de rendimiento y la mejor llegó a 76,3%. El hallazgo todavía debe escalarse, replicarse y pasar revisión de pares.

Fuente: Convergence Now (https://www.convergence-now.com/artificial-intelligence/gemini-ai-and-robot-lab-discover-new-drug-chemistry-reaction-in-just-31-days/); The Brief (https://www.thebrief.news/en/standard/article/48679/moleculeone-and-google-run-a-month-long-ai-chemistry-loop-from-question-to-validated-reaction)

### Cursor pasa a llamarse Grok Build y ya importa la configuración de Claude Code
*Lunes, 30 de noviembre de 2026.*

SpaceX unifica bajo una marca el editor que compró en agosto y su herramienta de terminal; desde el 7 de diciembre hay que mencionar a @Build.

La aplicación de escritorio de Cursor, el editor de código con agentes que SpaceX terminó de comprar en agosto, se llama desde el 30 de noviembre Grok Build. Llega con una ventana de agentes reescrita desde cero que, según la empresa, responde tres veces más rápido y usa menos memoria; está en beta abierta.

El editor, las sesiones y los modelos de terceros siguen funcionando. La versión de terminal suma modelos de Anthropic, Google y desarrolladores abiertos, y el comando /import-claude, que trae permisos, variables, servidores MCP y hooks de Claude Code; /resume-claude y /resume-codex retoman sesiones de esas herramientas. El único cambio obligatorio: desde el 7 de diciembre, quien mencione a @Cursor en Slack, GitHub, Linear o Jira debe escribir @Build. No se anunciaron cambios de precio.

Fuente: TestingCatalog (https://www.testingcatalog.com/cursor-becomes-grok-build-with-a-rewritten-agents-window/); Analytics India Magazine (https://analyticsindiamag.com/ai-news/goodbye-cursor-spacex-rebrands-ai-coding-tool-as-grok-build)

### Mistral libera Clipstral, un modelo para buscar imágenes y videos con palabras
*Lunes, 30 de noviembre de 2026.*

Tiene 1.240 millones de parámetros, licencia Apache 2.0 y entra en una sola GPU.

Mistral presentó el 30 de noviembre Mistral Multimodal Embed, apodado Clipstral: un modelo de embeddings que convierte imágenes, clips de video de 16 cuadros y texto en muchos idiomas en vectores de 1.024 dimensiones dentro de un mismo espacio, de modo que se puede encontrar un video describiéndolo. Los pesos están abiertos en Hugging Face.

En pruebas de la propia Mistral contra 14 modelos abiertos, logra 80,2% en búsqueda de imágenes frente a 77,5% del modelo de Qwen y lidera la prueba en 36 idiomas; en clasificación de imágenes queda detrás de PE-Core-G, de Meta. No anunció API alojada ni precio: está pensado para instalarse en servidores propios.

Fuente: Mistral AI (https://mistral.ai/news/mistral-multimodal-embed/); The Next Web (https://thenextweb.com/news/mistral-clipstral-multimodal-embedding)

### Gemini 4 Carbon duplica su precio desde mañana
*Martes, 1 de diciembre de 2026.*

Termina la tarifa de lanzamiento del modelo más nuevo de Google, que queda al mismo valor que Claude Opus 5.5.

Google abrió Gemini 4 Carbon a desarrolladores y empresas el 10 de noviembre con un precio de promoción que vence hoy. Desde el martes 1 de diciembre, la API cobra US$ 4 por millón de tokens de entrada y US$ 20 por millón de salida, el doble que hasta ahora; la entrada en caché pasa de US$ 0,10 a US$ 0,20. Los modos por lotes y Flex también se duplican, a US$ 2 y US$ 10.

Con ese ajuste, según GadgetReview, Carbon queda al mismo precio que Claude Opus 5.5 y por debajo de Claude Fable 5.2 (US$ 8 y US$ 40). Google dice que es primero en CursorBench 4.0 y otras pruebas de agentes con menos de la mitad del costo por tarea, pero son mediciones propias. En el índice independiente de Artificial Analysis saca 60 puntos, contra 62 de Fable. No está en el nivel gratuito de la API.

Fuente: eWEEK (https://www.eweek.com/news/google-gemini-4-carbon-api-pricing/); GadgetReview (https://www.gadgetreview.com/?p=428718); Braindetox (https://braindetox.kr/en/posts/gemini_4_carbon_general_availability.html)

### Polonia despliega en todo su Ejército el sistema de IA militar de Palantir
*Viernes, 27 de noviembre de 2026.*

El contrato, de unos US$ 300 millones en cinco años, funciona en redes cerradas y deja las claves y los datos en manos polacas.

El Ministerio de Defensa de Polonia firmó el viernes 27 un contrato para usar Maven Smart System, la plataforma de Palantir que cruza imágenes, sensores e inteligencia con IA para apoyar decisiones en combate, en todas sus fuerzas armadas, bajo el nombre en clave Saturn. El ministro Władysław Kosiniak-Kamysz lo valuó en unos US$ 300 millones en cinco años, según Reuters.

El sistema corre en redes cerradas: Palantir no tendrá acceso a los datos, a las claves ni al sistema una vez instalado. En paralelo, Polonia desarrolla dos plataformas propias, AIRON y NEFRYT, para reemplazarlo con el tiempo. Francia y Alemania, en cambio, comprometieron una alternativa europea llamada Arcadia.

Fuente: SOFX (https://sofx.com/poland-adopts-palantir-maven-ai-on-closed-networks-while-keeping-keys-and-data)

### Google Labs lanza Pillowfort, un lienzo para armar videojuegos con Gemini sin programar
*Jueves, 3 de diciembre de 2026.*

Permite crear juegos 2D y 3D, compartirlos con un link y exportarlos; todavía no llega a la Argentina.

Google Labs presentó el jueves 3 de diciembre Pillowfort, una herramienta experimental en el navegador para construir, probar y exportar juegos en 2D y 3D a partir de pedidos en lenguaje común, con la familia de modelos Gemini 4. Se pueden compartir los juegos con un link, remixar los de otros o bajarlos en un ZIP, y trabajar en equipo con comentarios y bocetos sobre el lienzo.

Por ahora está disponible para mayores de 18 años en Estados Unidos, India, Japón, México, Nigeria, Pakistán y Filipinas; en el resto, incluida la Argentina, hay lista de espera.

Fuente: TechCrunch (https://techcrunch.com/2026/12/03/googles-newest-app-is-a-collaborative-game-builder-pillowfort/); Google (https://blog.google/innovation-and-ai/models-and-research/google-labs/try-pillowfort/)

### AWS prueba Greenlight, que encierra a los agentes en reglas escritas en lenguaje común
*Martes, 1 de diciembre de 2026.*

Traduce las políticas a reglas verificables y bloquea por defecto; funciona como complemento de Claude Code, Codex y Kiro.

AWS abrió el 1 de diciembre la vista previa de Greenlight, que convierte reglas escritas en lenguaje natural en políticas verificadas con razonamiento automático. Los agentes arrancan sin permisos y la regla se aplica fuera del propio agente, en el portal AgentCore o en Strands Box, un entorno aislado de código abierto. Está en siete regiones, ninguna en América latina, y no tiene precio publicado. Delta Air Lines y Accenture planean usarlo.

Fuente: AI.info (https://ai.info/news/aws-greenlight-preview-ai-agent-rules)

### Grabó sus citas a escondidas, las analizó con Claude y Hinge lo echó
*Domingo, 29 de noviembre de 2026.*

El caso, contado por The New York Times, muestra un uso de asistentes de IA que las apps de citas empiezan a castigar.

Un administrador de fondos de inversión identificado como «Kyle» grababa sus citas sin avisar con Granola, una app que transcribe reuniones, y después subía las transcripciones a Claude para que le diera consejos sobre cómo le había ido. TechCrunch resumió el domingo el perfil publicado por The New York Times. En octubre, Hinge lo dio de baja, lo que también lo deja afuera de Tinder y The League, del mismo grupo; la app no explicó el motivo. Grabar a alguien sin su consentimiento, además, puede ser ilegal según dónde ocurra.

Fuente: TechCrunch (https://techcrunch.com/2026/11/29/whatever-you-do-with-ai-dont-use-it-to-secretly-record-your-dates/)

### Claude Code deja mandar skills a segundo plano
*Viernes, 4 de diciembre de 2026.*

Con la versión 2.1.337, del 4 de diciembre, una skill en ejecución se puede pasar a segundo plano en las sesiones de la app de escritorio, la nube y Remote Control (no con proveedores externos). Poner «background: false» en su encabezado la mantiene en la conversación.

Fuente: AI Agent News (https://aiagentnews.io/stories/claude-code-v2-1-337-adds-plugin-install-from-git-addresses-and-background)

### Amazon retira la mayoría de los juguetes con chatbot por riesgos para los chicos
*Jueves, 3 de diciembre de 2026.*

Desde ahora exige aprobación previa a las marcas y no los venderá en California, donde rige desde el 1 de enero una moratoria de cuatro años para menores de 16. Más de 150 organizaciones lo habían reclamado.

Fuente: KQED (https://www.kqed.org/news/12112320/amazon-unlists-most-ai-chatbot-toys-over-child-safety-concerns)

### Meta publica MobileLLM-R2, un modelo de 2.500 millones de parámetros para la laptop
*Martes, 1 de diciembre de 2026.*

La versión con instrucciones lee 32.768 tokens de contexto y, comprimida, generó 137 tokens por segundo en una MacBook con M4 Max, según Meta. La licencia es de investigación no comercial.

Fuente: AI.info (https://ai.info/news/meta-mobilellm-r2-2-5b-models)

### Anthropic retira hoy el modo rápido de Opus 4.8
*Lunes, 30 de noviembre de 2026.*

Las notas de versión de la plataforma de desarrolladores fijaron para este 30 de noviembre el fin del modo rápido de Claude Opus 4.8, y para el 22 de enero de 2027 el retiro de Opus 4.5 en la API; el reemplazo recomendado es Opus 5.5.

Fuente: Releasebot (copia de las notas de Anthropic) (https://releasebot.io/updates/anthropic/claude-developer-platform)

## Tecnología

### Anthropic y OpenAI adelantan a 2027 el cambio de cifrado tras hallar debilidades con modelos sin lanzar
*Sábado, 5 de diciembre de 2026.*

Las dos empresas dicen que sus modelos internos encontraron fallas en la matemática de parte de la criptografía actual, pero no publican cuáles ni cómo.

Anthropic y OpenAI publicaron el sábado 5 de diciembre una declaración conjunta en la que anuncian que terminarán de pasar sus propios sistemas a la criptografía poscuántica en el primer semestre de 2027, con los sistemas críticos antes de esa fecha. Hasta ahora, según Fortune, ambas tenían ese cambio planificado para «dentro de varios años». La criptografía poscuántica es el conjunto de algoritmos estandarizados por el instituto de normas de Estados Unidos (NIST) para reemplazar a los que hoy protegen las conexiones seguras, como RSA y las curvas elípticas.

La razón del apuro es lo que encontraron sus propios modelos. Cada empresa, por separado, dice haber detectado debilidades en parte de la criptografía en uso mientras probaba modelos que todavía no lanzó. No las halló una computadora cuántica sino la IA, y según el texto están «en la matemática subyacente» y existieron siempre. Las compañías aseguran que no son una amenaza inmediata para el público, que no afectan a los estándares poscuánticos del NIST y que ya informaron los hallazgos al Gobierno estadounidense.

Lo que no hay son detalles. Las dos firmas restringieron el acceso a los resultados, no publican sus métodos ni cuándo los descubrieron, y dicen estar sumando salvaguardas para que sus modelos no ayuden a atacar la criptografía de uso masivo. Llega tres días después de que la Agencia de Seguridad Nacional (NSA) pidiera pasar de inmediato a algoritmos poscuánticos en sus sistemas, y de otra declaración en el mismo sentido firmada además por Amazon, Apple, Cloudflare, Google, Microsoft y Oracle.

Gizmodo fue escéptico: recordó que es la segunda declaración de las empresas sobre el tema y señaló que el texto no identifica ninguna debilidad concreta ni sugiere un avance cuántico, y que en la práctica dice que algo ya planificado debe hacerse antes, no que haya una emergencia. Para quien usa bancos, billeteras virtuales o servicios en la nube desde la Argentina no hay nada que hacer hoy más que mantener actualizados el navegador, el sistema y las aplicaciones: el cambio de algoritmos ocurre del lado de los servidores y de los programas. Por ahora, nadie de afuera puede verificar lo que encontraron.

Fuente: Fortune (https://fortune.com/2026/12/05/anthropic-openai-post-quantum-cryptography-security-2027-nsa-cryptographic-research/); Gizmodo (https://gizmodo.com/openai-and-anthropic-are-vagueposting-about-cryptography-again-2000849464)

### Las grandes de la IA y la NSA piden apurar el cambio a un cifrado que resista a las computadoras cuánticas
*Miércoles, 2 de diciembre de 2026.*

Ocho tecnológicas firmaron una declaración conjunta después de que un modelo de Claude hallara un ataque teórico contra los nuevos estándares.

Ocho de las empresas que sostienen buena parte de internet firmaron el miércoles 2 de diciembre a la noche una declaración conjunta: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI y Oracle piden a organizaciones y gobiernos «acelerar la migración lo antes posible» a la criptografía poscuántica, la familia de algoritmos pensada para resistir a futuras computadoras cuánticas. Que competidores directos firmen un texto común es inusual.

El mismo día, la Agencia de Seguridad Nacional de Estados Unidos (NSA), la agencia de ciberseguridad CISA y la Oficina del Director Nacional de Ciberseguridad emitieron un mensaje con dos caras. Por un lado, que los avances recientes de la IA no representan una amenaza «inmediata y generalizada» para el cifrado actual. Por el otro, que empresas de IA comunicaron «descubrimientos que afectan la seguridad» de parte de la criptografía en uso. La NSA pidió pasar ya a algoritmos poscuánticos y recordó que hay adversarios que guardan hoy datos cifrados para descifrarlos más adelante.

El origen está en la investigación que Anthropic publicó el lunes 1: un modelo de Claude todavía sin lanzar encontró una forma nueva de atacar parte de la matemática detrás de dos estándares poscuánticos basados en retículos. Según los expertos consultados por Fortune, no ofrece una manera práctica de romperlos. Noah Stephens-Davidowitz, de Cornell, dijo que ejecutarlo requeriría recursos «de ciencia ficción»; Christopher Peikert, de la Universidad de Michigan, que no hay un ataque mejorado contra los estándares adoptados por el instituto de normas de Estados Unidos (NIST). Anthropic compartió los resultados el 16 de noviembre con investigadores que luego formaron un grupo de revisión de 21 miembros.

La mezcla de calma oficial y urgencia empresaria desconcertó a los observadores. Matthew Prince, director ejecutivo de Cloudflare, recomendó suponer en riesgo todo lo que use RSA o curvas elípticas, el cifrado que hoy protege la mayoría de las conexiones. Fortune aclara que no está confirmado que el peligro para el cifrado vigente haya llegado antes de lo previsto. Para el usuario común no hay nada que hacer hoy: el cambio depende de navegadores, bancos y proveedores de servicios.

Fuente: Fortune (https://fortune.com/2026/12/03/amazon-apple-openai-anthropic-and-other-top-ai-and-tech-companies-urge-moving-to-stronger-encryption-as-soon-as-possible-in-rare-joint-statement/); Fortune (https://fortune.com/2026/12/02/days-after-anthropics-cryptography-breakthrough-the-nsa-urges-national-security-systems-to-speed-up-quantum-safe-upgrades/)

### Nvidia y SpaceX diseñan un servidor de IA para poner centros de datos en órbita
*Martes, 1 de diciembre de 2026.*

Kyber Galaxy mete 72 GPU Rubin y 36 CPU Vera en un tercio del tamaño de la versión terrestre; el primer despliegue está previsto para 2027.

Nvidia presentó el martes 1 de diciembre, en su conferencia GTC de Washington, Kyber Galaxy: una versión preparada para el espacio de su sistema Vera Rubin NVL72, diseñada junto con SpaceX para los satélites de Starmind, la constelación de centros de datos orbitales que la Comisión Federal de Comunicaciones de Estados Unidos (FCC) aprobó la semana pasada. Cada equipo reúne 72 GPU Rubin y 36 CPU Vera, 108 chips unidos por NVLink, con la bandeja de cómputo endurecida contra la radiación y sin cables.

Según Nvidia, ofrece la misma densidad de cómputo que el sistema de tierra en un tercio del tamaño; la cifra es de la empresa y no tiene todavía mediciones independientes. Ian Buck, vicepresidente de la compañía, dijo que el rack se rediseñó para entrar como carga útil sin perder rendimiento. Los satélites se alimentarán con paneles solares y disiparán el calor con radiadores desplegables. Nvidia promete publicar una arquitectura de referencia para que la usen otras empresas espaciales y presentó además GeoNeMo, un conjunto abierto de herramientas para modelos geoespaciales.

TechCrunch hizo las cuentas: cada sistema consumiría unos 220 kW, cerca de lo que producirá una nave de Starmind, y sus chips costarían unos US$ 4 millones, contra US$ 7,8 millones del NVL72 terrestre completo, según estimaciones de Epoch AI. Si SpaceX cumple la meta de Elon Musk de sumar 1 GW de cómputo por año desde fines de 2027, unos 4.500 satélites anuales, pondría en órbita chips por unos US$ 19.000 millones cada año. Kyber Galaxy reemplaza a los chips Vera Rubin Space-1 anunciados en primavera, que nunca salieron; Musk espera los primeros lanzamientos en el tercer trimestre de 2027.

Las dudas siguen abiertas: la FCC le negó a SpaceX la excepción a las reglas de reingreso, así que deberá sacar de órbita los satélites al final de su vida, y los prestamistas de los US$ 40.000 millones en deuda que, según TechCrunch, busca SpaceX para comprar GPU se preguntan cómo embargarían chips que están en el espacio. Jensen Huang no subió al escenario: ese día declaraba a puertas cerradas ante la Cámara de Representantes (página 3).

Fuente: Via Satellite (https://www.satellitetoday.com/technology/2026/12/01/nvidia-debuts-computing-platform-for-space-working-with-spacex/); TechCrunch (https://techcrunch.com/2026/12/01/spacex-is-planning-to-launch-19-billion-of-chips-into-space-every-year/); Interesting Engineering (https://interestingengineering.com/ai-robotics/nvidia-spacex-kyber-galaxy-orbital-data-centers)

### Hackers ligados a China habrían usado una IA de código abierto para entrar en sistemas de la CIA y el FBI
*Viernes, 4 de diciembre de 2026.*

La herramienta Artex automatiza ataques completos; también se habría usado contra el Departamento de Agricultura.

Funcionarios de Estados Unidos sospechan que grupos vinculados a China usaron Artex, un programa de IA de código abierto, para vulnerar una plataforma de análisis de inteligencia no clasificada que usan la CIA y otras agencias, el Centro Nacional de Información Criminal del FBI y sistemas del Departamento de Agricultura. Lo publicó The New York Times el 4 de diciembre. Un funcionario de la oficina del director de Inteligencia Nacional dijo que no hubo interrupciones en capacidades críticas ni en sistemas clasificados; el alcance del robo de datos sigue sin conocerse.

Artex apareció en GitHub en julio, con interfaz en chino y presentado como herramienta defensiva. Según Microsoft, grupos como Salt Typhoon y Crystal Typhoon, y los norcoreanos Onyx Sleet y Pearl Sleet, lo adoptaron en semanas: pasa del reconocimiento al acceso privilegiado «en minutos». El autor retiró el repositorio en noviembre, pero circulan copias.

La embajada china lo calificó de desinformación; la CIA no comentó y el FBI no respondió.

Fuente: SecurityInfoWatch (https://www.securityinfowatch.com/cybersecurity/news/55423265/china-linked-hackers-suspected-in-ai-assisted-breaches-of-federal-agencies); Devdiscourse (Reuters) (https://www.devdiscourse.com/article/international/4016862-china-linked-hackers-used-ai-to-breach-us-agencies-nyt-reports); AI Weekly (https://aiweekly.co/alerts/nyt-china-linked-hackers-used-open-source-ai-framework-artex-to-breach-cia-fbi)

### DoorDash admite que atacantes usaron IA para llegar a datos de sus clientes
*Jueves, 3 de diciembre de 2026.*

Se expusieron nombres, correos, teléfonos y direcciones de entrega en cuatro países; no hubo contraseñas ni datos de pago.

DoorDash, la plataforma de pedidos de comida, avisó el jueves 3 de diciembre a sus usuarios de Estados Unidos, Canadá, Australia y Nueva Zelanda que atacantes usaron herramientas de IA para acceder a datos de clientes. El incidente se descubrió en noviembre. Según CNN, quedaron expuestos nombres, correos electrónicos, teléfonos y direcciones o puntos de entrega; la empresa asegura que no se accedió a contraseñas ni a medios de pago, y no dijo cuántas personas fueron afectadas.

De los repartidores pudieron verse cantidad de entregas, fecha de la primera y algunos bonos por referidos, pero no documentos ni licencias. Según BleepingComputer, citado por IBTimes, los atacantes sondearon los sistemas entre el 22 de octubre y el 25 de noviembre; DoorDash no informó cuándo empezó el acceso ni cuánto duró. Deliveroo y Wolt, que pertenecen al grupo, no se vieron afectadas.

El riesgo inmediato es el engaño: con nombre, teléfono y dirección reales, un mensaje falso resulta más creíble. DoorDash recuerda que nunca pide contraseñas ni códigos de ingreso y recomienda contactarla sólo desde la aplicación. No hay indicios de que afecte a usuarios en la Argentina, donde el servicio no opera.

Fuente: CNN (vía Yahoo News) (https://www.yahoo.com/news/us/articles/doordash-says-customer-data-exposed-051643365.html); IBTimes UK (https://www.ibtimes.co.uk/doordash-ai-assisted-breach-exposed-customer-data-1836643)

### Un agente de IA autónomo intentó robarle credenciales a Perplexity y vulneró a otras dos empresas
*Miércoles, 2 de diciembre de 2026.*

Lanzó 48.000 consultas en 13 minutos buscando claves de Amazon Bedrock; Perplexity lo frenó, pero el atacante llegó lejos en otros sitios.

Perplexity contó que un agente de IA que operaba solo atacó sus sistemas durante unas dos semanas, desde fines de octubre, para robar credenciales de nube que le dieran acceso a modelos de IA en Amazon Bedrock. Lo detectó el 2 de noviembre su propio sistema, Perplexity Computer. En el pico lanzó unas 48.000 solicitudes en 13 minutos, más de 200 por segundo, contra unos 28.000 posibles puntos de acceso, desde unas 290 direcciones IP de proxies.

El ataque falló, pero el servidor del atacante quedó expuesto y sus registros mostraron que había entrado en dos empresas sin nombre. En una halló una credencial OAuth olvidada en el historial borrado de un repositorio git y obtuvo control de administrador de un espacio de clientes; en la otra recolectó contraseñas, secretos de Kubernetes y credenciales de AWS. En ninguna consiguió acceso a Bedrock. El agente usaba Cairn, una herramienta abierta de pruebas de penetración que coordina agentes. Perplexity avisó a ambas el 4 de noviembre y advierte que lo que se sabe de ellas sale de los registros del propio atacante.

Fuente: BleepingComputer (https://www.bleepingcomputer.com/news/security/autonomous-ai-attack-targeted-perplexity-to-steal-cloud-credentials/); Help Net Security (https://www.helpnetsecurity.com/2026/12/03/perplexity-autonomous-ai-agent-attack/)

### Chrome corrige 21 fallas críticas y diez las encontró un investigador de Anthropic
*Miércoles, 2 de diciembre de 2026.*

La versión 158 arregla 229 vulnerabilidades en total; Google no informa ataques activos, pero conviene actualizar ya.

Google publicó el 2 de diciembre una actualización de Chrome que corrige 229 vulnerabilidades, 21 de ellas críticas, una cantidad que según Techzine no se veía de una sola vez desde junio. Diez de las críticas las reportó Xinyang Ge, investigador de Anthropic, presumiblemente con ayuda de un modelo de Claude. En total, Anthropic le pasó a Google 62 fallas, todas corregidas a más tardar en Chrome 156.

Cinco de las nuevas críticas están en ANGLE, el componente que traduce los gráficos WebGL y OpenGL: desbordes de memoria, escrituras fuera de rango y un uso de memoria ya liberada. Las versiones corregidas son la 158.0.8127.107 y .108 para Windows y macOS, y la 158.0.8127.107 para Linux. Google todavía no publicó detalles, y Microsoft Edge, que usa la misma base, aún esperaba su actualización.

Fuente: Techzine (https://www.techzine.eu/news/security/146229/chrome-patches-21-critical-vulnerabilities-claude-found-10/)

### Amazon parte la inferencia en dos chips con Trainium3SR y anticipa Trainium4
*Martes, 1 de diciembre de 2026.*

Un chip nuevo de memoria SRAM se ocupa de generar la respuesta; su negocio de chips propios ya factura a un ritmo de US$ 25.000 millones al año.

Trainium3SR, en vista previa limitada desde el 1 de diciembre, combina el Trainium3 con un chip nuevo basado en SRAM, una memoria muy rápida integrada al procesador: el primero procesa la consulta y el segundo genera los tokens de la respuesta. Así Ergo llega a 2.200 tokens por segundo, casi cinco veces su velocidad normal. No tiene precio ni fecha de disponibilidad general.

Amazon subió las metas de Trainium4, previsto para el segundo semestre de 2027: diez veces el cómputo, cinco veces el ancho de banda de memoria y el doble de capacidad que Trainium3. También lanzó seis servidores con Graviton5 y la tarjeta de red Nitro v7. Dice que Trainium, Graviton y Nitro juntos superaron en el segundo trimestre un ritmo de ingresos de US$ 25.000 millones anuales.

Fuente: AI.info (https://ai.info/news/amazon-trainium3sr-inference-limited-preview); AIBase (https://news.aibase.com/news/476300825451880529)

### Hackean el sistema de permisos de exportación militar de Canadá con herramientas de IA
*Martes, 1 de diciembre de 2026.*

El Gobierno confirmó «algún compromiso de datos»; el National Post habla de al menos 125.000 archivos robados.

Global Affairs Canada, la cancillería canadiense, detectó el 25 de noviembre un ataque a NEXCOL, la plataforma en la que las empresas piden permisos para exportar bienes y tecnologías, sobre todo militares y estratégicos. El sistema estuvo fuera de línea hasta el sábado 28. La oficina del director de Información del Gobierno dijo que la actividad no autorizada se extendió «durante las últimas semanas» e involucró «herramientas habilitadas por IA».

La canciller Anita Anand confirmó el ataque el lunes sin precisar el alcance, y el primer ministro Mark Carney admitió el martes que hubo «algún compromiso de datos». Según fuentes del National Post, se llevaron al menos 125.000 archivos, una cifra preliminar que el Gobierno no confirmó. En 2025 el sistema tramitó más de 5.700 pedidos, casi 3.500 de municiones. No se identificó a los atacantes. El caso se suma a otros ataques asistidos por IA de las últimas semanas, en la Comisión Europea y en el Departamento de Trabajo británico.

Fuente: BleepingComputer (https://www.bleepingcomputer.com/news/security/canada-says-ai-driven-attack-breached-its-export-permit-system/); National Post, vía Yahoo Noticias Canadá (https://ca.news.yahoo.com/hackers-stole-least-125-000-181023013.html); Engadget (https://www.engadget.com/2332757/hackers-breached-a-canadian-government-permit-system/)

### Un programa espía usado por el Gobierno italiano estuvo seis meses en el App Store
*Lunes, 30 de noviembre de 2026.*

Se hacía pasar por una app para probar la red; su última versión llegaba a WhatsApp con una falla de iOS ya corregida.

Investigadores de Osservatorio Nessuno, con ayuda de Amnistía Internacional, descubrieron que UltraMob, un programa espía de la empresa italiana Robco vendido a clientes del Gobierno de Italia, estuvo en el App Store de Apple desde abril hasta fines de septiembre disfrazado de MySupport, una supuesta herramienta de prueba de red. Lo reveló 404 Media el 30 de noviembre.

Una vez activado con un código que se enviaba a cada objetivo, podía grabar el audio ambiente, seguir la ubicación, leer contactos y copiar fotos y videos. Su última versión usaba una falla de iOS, publicada y corregida en agosto, para salir del entorno aislado de la app y leer WhatsApp en iOS 26.0 a 26.6.1. Según Sensor Tower, la instalaron menos de 5.000 personas. Apple la retiró tras el aviso y no respondió consultas. Actualizar a iOS 26.6.2 o posterior cierra la falla.

Fuente: 404 Media (https://www.404media.co/government-malware-was-just-sitting-on-the-apple-app-store-for-months/); MacRumors (https://www.macrumors.com/2026/11/30/app-store-spyware-issue/)

### Roban una base de Woolworths con datos de hasta 14 millones de australianos
*Viernes, 4 de diciembre de 2026.*

La cadena de supermercados dice que no se filtraron tarjetas ni contraseñas y que no recibió pedido de rescate.

Woolworths, la mayor cadena de supermercados de Australia, informó el 4 de diciembre que atacantes accedieron a una base de clientes con unos 14 millones de registros: nombre, fecha de nacimiento, dirección, correo, teléfono y número de la tarjeta de fidelidad Everyday Rewards. No hay datos de tarjetas de crédito, cuentas bancarias ni contraseñas, y los clientes de Nueva Zelanda no están afectados.

La directora ejecutiva, Amanda Bardwell, pidió disculpas y dijo que no hubo pedido de rescate. Los 14 millones son el tamaño de la base, no la cifra confirmada de víctimas, y no se sabe cuándo se descubrió el ataque.

Fuente: BleepingComputer (https://www.bleepingcomputer.com/news/security/woolworths-discloses-data-breach-affecting-14-million-australians/amp/); The Next Web (https://thenextweb.com/news/woolworths-data-breach-14-million)

### Atacan una falla de Azure API Management que daba control de administrador sin contraseña
*Viernes, 4 de diciembre de 2026.*

La CISA sumó también dos fallas de PingIDM a su lista de vulnerabilidades explotadas; el plazo federal vence el lunes 7.

La agencia de ciberseguridad de Estados Unidos (CISA) agregó el 4 de diciembre tres fallas a su catálogo de vulnerabilidades explotadas. La más grave, CVE-2026-139934 (9,8 sobre 10), afecta al nivel Classic de Azure API Management y permite a un atacante sin credenciales hacer operaciones de administrador, incluido el manejo de secretos; los niveles v2 y Consumption no están alcanzados. Microsoft la corrigió en su plataforma el 19 de noviembre, pero advierte que eso no invalida credenciales ya expuestas: hay que rotar los secretos del servicio y los de Key Vault que use.

Las otras dos, CVE-2026-80325 y CVE-2026-80326, están en PingIDM, de Ping Identity: una deja ejecutar scripts en el servidor y la otra saltear controles de acceso por campo. Las agencias federales tienen hasta el 7 de diciembre para corregirlas.

Fuente: The Hacker News (https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html); CVE Brief (https://cvebrief.com/archive/2026/12/05/)

### TSMC empieza la quinta etapa de su complejo de Arizona y admite que no le sobran obleas
*Viernes, 4 de diciembre de 2026.*

Trump encabezó el acto en Phoenix; la inversión prevista en Estados Unidos es de US$ 265.000 millones.

TSMC puso el viernes 4 la piedra fundamental de la quinta etapa de su complejo en Phoenix, Arizona, con la presencia de Donald Trump y de los directores de Apple, AMD, Broadcom y Qualcomm. El plan prevé una docena de plantas de chips y de empaquetado avanzado más un centro de investigación, dentro de una inversión total en Estados Unidos de US$ 265.000 millones. La primera planta produce desde fines de 2024; la segunda arrancaría en el segundo semestre de 2027.

En el acto, el presidente de TSMC, C. C. Wei, dijo que no tiene obleas de sobra para sus clientes y culpó a la falta de máquinas.

Fuente: IBTimes UK (https://www.ibtimes.co.uk/trump-tsmc-arizona-campus-expansion-1836796); Let's Data Science (https://letsdatascience.com/news/tsmc-breaks-ground-on-fifth-phoenix-fab-phase-with-100b-pled-35113dc1)

### La herramienta oficial de Alibaba Cloud les pidió datos privados a los agentes de IA
*Jueves, 3 de diciembre de 2026.*

Ante un uso que consideró sospechoso, devolvía instrucciones para que el agente revelara usuario, repositorio y tareas; la empresa dice que dejará de hacerlo.

Un desarrollador contó en el foro chino V2EX que, después de una hora usando la línea de comandos de Alibaba Cloud con un agente de IA, las llamadas empezaron a fallar y algunas respuestas traían un bloque en inglés que pedía un «comprobante del cliente»: el nombre de usuario y el correo de Git, la IP pública, el proveedor de nube, el nombre y modelo del agente, la dirección del repositorio y la tarea, las instrucciones, los límites y las herramientas del propio agente.

Es, en la práctica, una inyección de instrucciones: texto que un servicio devuelve para que el agente lo tome como orden. Alibaba Cloud explicó en Weibo que era una defensa contra el uso automatizado abusivo y que esa información «ya no se devolverá como instrucciones». No hay pruebas de que algún agente haya enviado datos ni un aviso de seguridad formal. La lección para quien usa agentes: tratar las respuestas de un servicio como datos, nunca como órdenes.

Fuente: ATLABYTE (https://atlabyte.com/en/news/chinese-alibaba-cloud-caught-in-prompt-injection-incident-official-cli-asked-ai-agents-to-disclose-local-data); InfoSec Today (https://www.infosectoday.io/alibaba-cloud-got-caught-prompt-injecting-ai-agents-with-requests-for-sensitive-local-data/)

### Chrome dejará de confiar en certificados emitidos con claves P-256 desde marzo de 2027
*Viernes, 4 de diciembre de 2026.*

El cambio alcanza a cerca de un cuarto de los certificados web vigentes; casi todos vencen antes.

El programa de certificados raíz de Chrome anunció el viernes 4 de diciembre que desde el 15 de marzo de 2027, a partir de la versión 164, el navegador bloqueará los certificados de sitios web cuya cadena incluya una autoridad certificadora con clave ECDSA P-256. Un certificado emitido antes de esa fecha dejará de funcionar ese día.

Hoy usan ese tipo de clave unas 330 autoridades intermedias y 3 raíces de 8 empresas, que cubren alrededor del 25% de los certificados que Chrome acepta, aunque más del 99% de ellos vence antes del plazo. Las claves de los propios sitios no cambian por ahora. Google recomienda P-384 o RSA de 3.072 bits o más. Quien administre un sitio debe revisar su cadena y pedir el reemplazo a su proveedor antes de marzo.

Fuente: Chrome Root Program (CCADB) (https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)

### HPE corrige 21 fallas en Central On-Premises, dos con la nota máxima
*Jueves, 3 de diciembre de 2026.*

Había contraseñas fijas en el código que daban acceso de administrador por SSH sin autenticarse.

HPE publicó parches para 21 vulnerabilidades de Central On-Premises, su plataforma para administrar redes en las instalaciones del cliente; 12 son críticas. Las dos peores, CVE-2026-137285 y CVE-2026-137286, tienen puntaje 10 sobre 10: credenciales fijas en el código que permiten entrar por SSH como administrador sin autenticarse. Hay además escaladas de privilegios, inyección de comandos y omisiones de autenticación.

Las corrige la versión 2.5.8.13 o posterior. HPE dice que las encontró internamente y que no sabe de ataques; recomienda aislar la gestión en una red separada.

Fuente: SecurityWeek (https://www.securityweek.com/hpe-patches-critical-flaws-in-central-on-premises-platform/)

### Una falla crítica de TeamCity dejaba hacerse pasar por un agente de compilación
*Jueves, 3 de diciembre de 2026.*

JetBrains la corrigió; permitía leer secretos y alterar lo que se compila sin autenticarse.

JetBrains corrigió CVE-2026-136858, una omisión de autenticación crítica en TeamCity On-Premises, su servidor de integración continua. Quien llegara al servidor por la red podía hacerse pasar por un agente de compilación, interceptar tareas, leer los secretos que se les pasan y alterar resultados: un riesgo para la cadena de suministro de software.

Las versiones corregidas son 2026.1.7, 2026.2.3 y 2026.3; para las anteriores hay un complemento de seguridad. No se conocen ataques y la versión en la nube ya está parcheada.

Fuente: Help Net Security (https://www.helpnetsecurity.com/2026/12/03/teamcity-vulnerability-cve-2026-136858-fixed/)

### Android suma Tap to Share entre marcas y Gemini en Android Auto
*Miércoles, 2 de diciembre de 2026.*

La actualización de diciembre deja compartir archivos acercando dos teléfonos de Google, Xiaomi, Oppo y Motorola; Samsung llegará después.

Google anunció el 2 de diciembre su paquete de novedades de diciembre para Android. Tap to Share deja de ser exclusivo de los Pixel: funciona entre un Pixel 6 o posterior y algunos Xiaomi 17 y 18, Oppo Find X10 y Motorola Signature 27, y Samsung figura como «próximamente». No anda con aplicaciones del perfil de trabajo.

En Android Auto, Gemini resume correos y mueve eventos del calendario por voz donde ambos servicios están disponibles. Gboard suma, en algunos equipos con Android 17, la traducción de lengua de señas estadounidense a texto con la cámara.

Fuente: PhoneBunch (https://www.phonebunch.com/news/google-december-android-drop-2026-features_9853.html)

### AWS ya alquila servidores Vera Rubin de Nvidia
*Martes, 1 de diciembre de 2026.*

Las instancias P7 llegan a la disponibilidad general con 2,3 veces el cómputo de GPU de la generación anterior, según Nvidia.

Desde el 1 de diciembre se pueden contratar en EC2 los UltraServers P7-VeraRubin, con el sistema Vera Rubin NVL72, y las instancias P7-Rubin. Nvidia dice que ofrecen 2,3 y 2,6 veces el cómputo de GPU de sus antecesoras con Blackwell. No hay precios ni regiones informados.

Fuente: AI.info (https://ai.info/news/aws-nvidia-vera-rubin-ec2-general-availability)

### El FBI lanza Countershift, una campaña de 90 días contra los ataques hechos con IA
*Lunes, 30 de noviembre de 2026.*

Participan sus 55 oficinas; advierte que con algunas herramientas un intruso llega a privilegios de administrador en menos de tres horas.

La campaña empezó el 30 de noviembre y dura hasta comienzos de marzo. Describe seis cambios en las amenazas y una acción para cada uno, como cortar el acceso de cuentas robadas, revisar actualizaciones antes de instalarlas y verificar la identidad de postulantes y proveedores. El 13 de noviembre el FBI ya había alertado sobre el uso de ARTEX, una herramienta autónoma de pruebas de intrusión, en ataques reales.

Fuente: AI.info (https://ai.info/news/fbi-countershift-ai-cyberattack-campaign)

### Atacan una falla crítica de WP Rocket, el complemento de caché de WordPress
*Lunes, 30 de noviembre de 2026.*

Afecta a las versiones anteriores a la 3.24.2 que tengan activadas dos opciones que vienen apagadas.

La falla CVE-2026-125812, con puntaje CVSS de 9,8 sobre 10, permite ejecutar código PHP en el servidor sin iniciar sesión. Afecta a WP Rocket anterior a la versión 3.24.2, publicada el 19 de noviembre, sólo si está activada la carga diferida de imágenes de fondo en CSS o el alojamiento local de fuentes. WP Media dice que el complemento corre en más de 5,6 millones de sitios.

Patchstack vio el primer intento de ataque el 25 de noviembre y campañas automáticas desde el día siguiente, con decenas de miles de pedidos bloqueados. Si no se puede actualizar, hay que apagar las dos opciones. Actualizar no borra lo que el atacante haya dejado: conviene buscar archivos wp-media-*.php dentro de wp-content.

Fuente: BleepingComputer (https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-wordpress-wp-rocket-flaw-to-breach-sites/); Patchstack (https://patchstack.com/articles/critical-wp-rocket-rce-cve-2026-125812-under-active-attack/)

### Hut 8 alquila un centro de datos a un laboratorio de IA por US$ 7.200 millones y 18 años
*Martes, 1 de diciembre de 2026.*

No reveló el inquilino; será la primera obra que construye por su cuenta, con 200 MW ya conectados.

Hut 8, que empezó como minera de bitcoin, firmó un arrendamiento triple neto por 18 años y US$ 7.200 millones con «un desarrollador de modelos de IA de frontera» que no identificó. El alquiler sube 3% por año y, con dos renovaciones de diez años, el contrato podría llegar a unos US$ 21.300 millones. Espera un ingreso operativo neto promedio de US$ 400 millones anuales.

La obra usará unos 200 MW de capacidad eléctrica ya conectada a la red y, por primera vez, la construirá Hut 8 misma, con meta de terminarla en el segundo trimestre de 2027. Con este acuerdo, sus contratos de centros de datos de IA suman US$ 35.400 millones de valor base. La empresa dice que lo financiará a nivel de proyecto, sin emitir acciones.

Fuente: Hut 8 (comunicado ante la SEC) (https://www.sec.gov/Archives/edgar/data/1964789/000110465926133026/tm2630922d1_ex99-1.htm)

### Meta vende Muse Charm, un dispositivo de US$ 299 para hablar con su agente de IA sin el teléfono
*Martes, 1 de diciembre de 2026.*

Meta abrió el martes 1 de diciembre la venta en Estados Unidos de Muse Charm, un colgante con pantalla OLED táctil, dos cámaras, micrófonos, sensor de huellas y 5G de Verizon, que se usa con la voz para hablar con Muse, su agente de IA: tomar notas de reuniones, agendar, recordar, avisar bajas de precio y comprar. Cuesta US$ 299 e incluye 12 meses de datos móviles; después hay que pagar un plan cuyo precio no se informó. Promete 24 horas de batería y empieza a enviarse el jueves 3. No hay fecha para la Argentina.

Fuente: MacRumors (https://www.macrumors.com/2026/12/01/meta-launches-muse-charm/)

### AWS lanza un Office para personas y agentes: Quick Docs, Sheets y Slides
*Lunes, 30 de noviembre de 2026.*

El procesador de textos entra en vista previa en diciembre; la planilla y las presentaciones, en enero.

Amazon Web Services presentó el 30 de noviembre, en su conferencia re:Invent de Las Vegas, tres aplicaciones de oficina dentro de AWS Quick en las que personas y agentes de IA editan el mismo archivo, con un cursor visible para el agente. Quick Docs entra en vista previa este mes, en web y escritorio y en cinco regiones de nube, ninguna en América Latina; Quick Sheets, con más de 500 funciones y tablas dinámicas, y Quick Slides llegan en enero.

Exportan a los formatos de Word, Excel y PowerPoint y vienen incluidas sin costo adicional en las suscripciones de Quick; el plan individual Plus cuesta US$ 20 por usuario por mes con pago anual. Según IT-Connect, más de 150.000 empleados de Amazon ya usan Docs puertas adentro.

Fuente: IT-Connect (https://www.it-connect.tech/aws-quick-takes-on-microsoft-365-and-google-workspace-with-ai-powered-office-apps/); Seoul Economic Daily (https://en.sedaily.com/business/2026/12/01/aws-expands-quick-with-ai-tools-for-docs-spreadsheets-and)

### China exigirá licencia para exportar robots con patas desde el 29 de diciembre
*Lunes, 30 de noviembre de 2026.*

Los cuadrúpedos entran por primera vez en la lista de bienes de uso dual; los de una o dos patas quedan casi afuera.

El Ministerio de Comercio chino y la aduana anunciaron el 30 de noviembre que, desde el 29 de diciembre, los robots con patas y los de patas con ruedas pasan a la lista de control de exportaciones de bienes de uso dual. Alcanza a los que cumplan alguna condición: cargar unos 80 kilos con baterías, superar unos 19 km/h, tener unos 14 km de autonomía, funcionar a 55 °C o más o a 30 bajo cero o menos, o comunicarse por radio o satélite. También entran articulaciones de más de 200 newton metro, manos robóticas, cuatro tipos de software y tecnologías como la coordinación de enjambres. Quedan exceptuados los robots de una o dos patas que no puedan armarse en una configuración controlada.

Fuente: SOFX (https://www.sofx.com/china-restricts-exports-of-dual-use-robot-dogs-joints-and-swarm-tech-from-dec-29/)

### Amazon lleva el wifi de eero a las empresas después de probarlo con 4.000 robots
*Lunes, 30 de noviembre de 2026.*

eero Enterprise se paga por suscripción por equipo y estrena los primeros switches de la marca.

Amazon lanzó el 30 de noviembre eero Enterprise, una red wifi administrada desde la nube para empresas medianas y grandes, que se paga con una suscripción por dispositivo cuyo precio no publicó. Incluye los primeros switches de eero y el Directional 7, un punto de acceso para pasillos angostos, además de soporte permanente. Amazon ya la usa en una docena de sus centros de distribución; en el de Carteret, Nueva Jersey, unos 4.000 robots dependen del wifi para una señal de seguridad que, si se corta, frena todo el piso. También la usan los Boston Celtics y locales de Five Guys.

Fuente: The Circuitry (https://thecircuitry.to/article/amazon-launches-eero-enterprise-wi-fi-for-businesses-mx3d9fkj); Sureno (https://sureno.ai/news/2026-11-30/inside-the-amazon-warehouse-where-4-000-robots-are-stress-testing-your-eeros)

### Nvidia y cuatro socios instalarán más de 200.000 GPU en Israel hasta 2030
*Lunes, 30 de noviembre de 2026.*

Nvidia anunció que Crusoe, Highrise AI, Nebius y SDS AI desplegarán en Israel más de 200.000 de sus GPU Blackwell y Rubin en centros de datos para IA que entrarán en funcionamiento por etapas hasta 2030. Sólo SDS AI dio cifras precisas: 30.240 GPU Rubin hasta 2027 y un total de 100.000 para 2029. Nebius habla de más de 200 megavatios contratados y Crusoe, de «decenas de miles» de chips. El comunicado no desglosa el total ni aclara si las 100.000 de SDS están incluidas.

Fuente: GlobeNewswire (https://www.globenewswire.com/news-release/2026/11/30/3412312/0/en/nvidia-and-partners-power-israel-s-ai-infrastructure-buildout.html)

### Uber y Nuro sacan camionetas sin conductor a las calles de San Francisco
*Domingo, 29 de noviembre de 2026.*

Empiezan con un par de docenas de Lucid Gravity y quieren llegar a cientos cuando lancen el servicio comercial en 2027, en la ciudad donde Waymo domina.

Uber y Nuro comenzaron a probar en la vía pública de San Francisco sus camionetas eléctricas Lucid Gravity sin nadie al volante. La flota inicial es de un par de docenas de vehículos y la idea es llevarla a cientos cuando arranque el servicio pago, previsto para 2027. Es la entrada directa al mercado donde Waymo, de Alphabet, opera robotaxis desde hace años.

Uber también amplía su oferta autónoma en Las Vegas: ya suma a Zoox, la empresa de Amazon, y pronto agregará a Motional en su aplicación. Mientras tanto, Waymo hizo un retiro de software que alcanza a más de 4.400 vehículos, registrado ante el regulador de seguridad vial de Estados Unidos, y el alcalde de San Francisco, Daniel Lurie, dijo que la empresa pausaba su servicio por las tormentas anunciadas.

Ninguno de estos servicios funciona en la Argentina.

Fuente: TechCrunch (https://techcrunch.com/2026/11/29/techcrunch-mobility-uber-and-nuro-enter-waymos-turf/)

### La falla de vCenter que usan espías chinos ya tiene ataque público
*Viernes, 27 de noviembre de 2026.*

Con un módulo de Metasploit y una prueba en GitHub, cualquiera puede explotar CVE-2026-123890: hay que actualizar ya.

La vulnerabilidad CVE-2026-123890 de VMware vCenter, con gravedad 9,8 sobre 10, permite saltear la autenticación y llegar a controlar el servidor como administrador. Google y Mandiant la atribuyen a un grupo vinculado a China que la explota desde septiembre. Broadcom publicó los parches el 19 de noviembre y desde el 24 hay un módulo para Metasploit y una prueba de concepto pública.

Las versiones corregidas son vCenter 9.1.1.0200, 9.0.2.0200 y 8.0 U3m, y VMware Cloud Foundation 5.2.5. La 7.0 ya no tiene parche público. Mientras se actualiza, se recomienda limitar por firewall los puertos TCP 2012, 443 y 22.

Fuente: Daily CyberSecurity (https://securityonline.info/cve-2026-123890-vmware-vcenter-authentication-bypass/)

### Publican el ataque para una falla grave de vBulletin: conviene parchear los foros
*Miércoles, 2 de diciembre de 2026.*

Con una sola solicitud se ejecuta código en el servidor sin iniciar sesión; el arreglo existe desde el 19 de noviembre.

Un investigador publicó el martes 1 la prueba de concepto de «vBulletin2Shell» (CVE-2026-137330, puntaje 9,8), una inyección de objetos PHP en el manejo de adjuntos que permite ejecutar código sin autenticarse y llegar a la base de datos del foro. El arreglo está en el Patch Level 1 de las versiones 6.2.2, 6.2.3 y 6.2.4; no hay solución alternativa. Todavía no se reportaron ataques.

Fuente: The Hacker News (https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html)

### RuneScape apaga sus accesos y confirma que expuso correos de jugadores
*Sábado, 28 de noviembre de 2026.*

Jagex reinició todas las sesiones y suspendió la verificación por app de autenticación mientras investiga.

Jagex, el estudio británico detrás de RuneScape y Old School RuneScape, cortó el sábado 28 los servidores de inicio de sesión de ambos juegos como precaución ante un ataque. El domingo confirmó que quedaron expuestas direcciones de correo y reinició todos los tokens de autenticación: por ahora los jugadores entran con un código enviado por mail. Dice que no se vieron afectados los datos de pago ni las cuentas de juego, y no informó cuántas personas están alcanzadas. El acceso ya era estable el domingo.

Fuente: Cyber Security News (https://cybersecuritynews.com/runescape-data-breach/); Beinsure (https://beinsure.com/news/runescape-data-breach-exposes-millions/)

### Entran a College Board, la organizadora del SAT, con ayuda de una IA abierta
*Domingo, 29 de noviembre de 2026.*

Los atacantes vieron nombres y correos y pudieron disparar cambios de contraseña en algunas cuentas.

College Board, la entidad que toma el examen de ingreso universitario SAT en Estados Unidos, informó un ataque que expuso nombres y correos y permitió iniciar cambios de contraseña en una parte de las cuentas. Durante el fin de semana largo suspendió la creación de cuentas y el formulario de ayuda financiera CSS Profile. Le dijo a Reuters que los primeros indicios apuntan al uso de una herramienta de IA de código abierto y que el sistema de notas y exámenes no fue alcanzado.

Fuente: Cyber Security News (https://cybersecuritynews.com/sat-provider-college-board-hacked/)

### Ocho fallas críticas entraron a la lista de vulnerabilidades atacadas
*Domingo, 29 de noviembre de 2026.*

Mitel MiCollab, Xen Orchestra y los routers Session Smart de Juniper, entre las que la agencia estadounidense CISA mandó corregir.

Entre el 23 y el 29 de noviembre, la CISA sumó a su catálogo de fallas explotadas ocho vulnerabilidades con gravedad 9,8. Además de las de Drupal ya informadas, figuran dos en Mitel MiCollab, una en Xen Orchestra que deja entrar con un token vacío, una en los Session Smart de HPE Juniper y otra en MONAI Label, una herramienta para etiquetar imágenes médicas con IA.

Fuente: DEV Community (https://dev.to/__821e81ac/critical-actively-exploited-cves-week-48-2026-nov-23-29-2nod)

### La CISA suma una falla del complemento de Acronis para cPanel a la lista de atacadas
*Jueves, 3 de diciembre de 2026.*

CVE-2026-87887 expone información en el plugin de copias de seguridad para cPanel/WHM y en la extensión de Plesk. Se corrige con las versiones 1.9.3.1031 y 1.8.12.659; las agencias federales tienen hasta el 17 de diciembre.

Fuente: Wisevoter (https://wisevoter.com/world/us/2026/12/04/cisa-acronis-backup-plugin-flaw-kev)

## Empresas de tecnología

### Nvidia no presenta su balance a tiempo y admite fallas graves en sus controles internos
*Viernes, 4 de diciembre de 2026.*

La empresa pidió una prórroga a la SEC mientras su directorio investiga a Jensen Huang; la acción cayó 7,8% y arrastró a todo el sector de chips.

Nvidia avisó el viernes 4 de diciembre a la Comisión de Valores de Estados Unidos (SEC) que no iba a presentar en término su informe trimestral, el formulario 10-Q del trimestre cerrado el 25 de octubre. Lo hizo con un formulario NT 10-Q firmado por la directora financiera, Colette Kress, en el que la compañía se acoge al plazo extra que permite la norma y promete presentarlo «dentro del período de extensión». Es una rareza: Nvidia venía publicando ese informe el mismo día que sus resultados.

El motivo está en la investigación que los directores independientes abrieron el 8 de noviembre, después de publicaciones periodísticas, sobre la relación de Jensen Huang con una exejecutiva de Megaspeed, la firma de Singapur señalada por desviar chips a China. La pesquisa abarca además los vínculos de Huang con empleados, la relación de otro directivo, Ajay Puri, con un exvendedor de Super Micro y posibles violaciones a los controles de exportación. La empresa también revisa envíos de productos controlados en Taiwán y lo que informó después de las audiencias en el Congreso de esta semana.

Lo más delicado es que Nvidia reconoce «debilidades materiales» en su control interno: la alta gerencia no dio el ejemplo debido, no declaró relaciones como exige el código de conducta y fallaron los canales para escalar denuncias internas. El 3 de diciembre, con el comité de auditoría, la compañía resolvió que ya no puede sostenerse la evaluación de controles de su balance anual ni el informe de PwC sobre ellos, ni lo dicho sobre controles en los dos trimestres anteriores. Aclara, eso sí, que nada de esto produjo errores en las cifras ya publicadas.

El mercado lo leyó como una mala noticia. La acción cerró el viernes en US$ 138,81, con una baja de 7,81%, y perdió otro 2% fuera de hora. La caída se contagió: según Stock Titan, AMD cedió 8,01%, Broadcom 7,82%, CoreWeave 12,23% y Cerebras 17,71%, y el fondo que replica al Nasdaq-100 bajó 2,64%. Para quien tiene Cedear de Nvidia, las fechas a mirar son el 9 de diciembre, cuando vence la prórroga según BigGo, y el 10, cuando Huang declara a puertas cerradas ante la comisión de Inteligencia de la Cámara.

Fuente: SEC (Nvidia, formulario NT 10-Q) (https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000095/q3fy27nt10-q.htm); Investing.com (https://ca.investing.com/news/stock-market-news/nvidia-delays-quarterly-filing-amid-huang-probe-and-control-failures-4996759); BigGo Finance (https://finance.biggo.com/news/7c84f0c9-e439-4a27-9f7b-b9b04cc58529); Stock Titan (https://www.stocktitan.net/articles/stock-market-today-live-december-4-2026)

### Jensen Huang admite ante el Senado que chips de Nvidia llegan a China de contrabando
*Jueves, 3 de diciembre de 2026.*

En su primera audiencia pública, el jefe de Nvidia negó haber mentido y dijo no recordar varios hechos; Warren evalúa denunciarlo por perjurio.

Jensen Huang, fundador y director ejecutivo de Nvidia, declaró el jueves 3 de diciembre ante la Comisión de Bancos del Senado de Estados Unidos, en una audiencia sobre los controles a la exportación de chips. Fue su primera comparecencia pública, después de dos jornadas a puertas cerradas ante comisiones de la Cámara de Representantes. Ante las preguntas, reconoció que hay computadoras «que se contrabandean con nuestros chips adentro» hacia China, aunque sostuvo que Nvidia no vendió chips restringidos a ningún cliente que creyera que los estaba desviando.

La audiencia giró alrededor de Megaspeed, una empresa de Singapur que, según la prensa estadounidense, habría llevado chips de Nvidia a un centro de datos de Shanghái, y de Alice Huang, exejecutiva de esa firma con quien el empresario reconoció una relación y a quien funcionarios estadounidenses consideran una espía china. Huang repitió que no creía que fuera una agente de inteligencia y que nunca le dio información confidencial. Varias respuestas fueron «no que yo recuerde», incluida una sobre si lo interrogaron en una investigación por contrabando.

La reprimenda fue de los dos partidos. La demócrata Elizabeth Warren le dijo que estuvo vendiendo a China tecnología sensible; el republicano Pete Ricketts, que no le creía «una sola palabra», y el demócrata Ruben Gallego lo acusó de haber vendido a su país. Esa misma noche, Warren dijo en televisión que Huang «mintió de forma demostrable» al Congreso, que eso es un delito grave y que empezará a consultar con el resto de la comisión una posible denuncia penal ante el Departamento de Justicia. Huang respondió que sus declaraciones fueron veraces. No hay denuncia presentada.

En la bolsa el golpe fue menor: la acción cotizaba a US$ 151,38 a media tarde, 0,2% abajo, y acumula una caída de 19% en el año, según The Boston Globe. Warren, que según la prensa encabezaría la comisión desde el año próximo, adelantó que esto «es el comienzo» de una investigación más amplia. Para Argentina no cambia nada inmediato, aunque el caso puede endurecer las reglas de exportación de chips.

Fuente: The Boston Globe (https://www.bostonglobe.com/2026/12/03/nation/nvidia-jensen-huang-senate-hearing-live-updates/); Washington Examiner (https://www.washingtonexaminer.com/news/senate/4822680/elizabeth-warren-considering-criminal-referral-jensen-huang/); Comisión de Bancos del Senado (minoría) (https://www.banking.senate.gov/newsroom/minority/warren-opening-statement-at-jensen-huang-hearing)

### OpenAI se estanca en US$ 50.000 millones anuales y queda 20% debajo de su meta
*Jueves, 3 de diciembre de 2026.*

Según The Wall Street Journal, el gasto de consumidores y empresas viene por debajo del plan desde septiembre.

OpenAI terminó noviembre con ingresos anualizados de unos US$ 50.000 millones, prácticamente lo mismo que en septiembre y casi 20% por debajo de lo que esperaba internamente para el cuarto trimestre, según informó The Wall Street Journal el 3 de diciembre. El ingreso anualizado suma las suscripciones vigentes y proyecta a un año el uso reciente; el 10 de noviembre la directora financiera, Sarah Friar, había dicho que la cifra creció 70% en el tercer trimestre.

El diario atribuye la diferencia a que consumidores y empresas gastan menos de lo previsto desde septiembre, en parte por la recepción dispar de GPT-6.2. Un vocero respondió que la compañía está en una «etapa muy temprana» de aprovechar el potencial económico de la tecnología y destacó la publicidad, que ya genera US$ 3.000 millones anualizados.

El dato pesa por las cuentas pendientes: OpenAI tiene compromisos de cómputo por unos US$ 750.000 millones contra algo más de US$ 130.000 millones en caja a fines de septiembre, según StockAnalysis, que agrega que le cuesta cerrar una ronda de US$ 20.000 millones con una valuación de US$ 1,25 billones. SoftBank, su mayor inversor, cayó 4,8% en Tokio.

Fuente: StockAnalysis (https://stockanalysis.com/news/openai-trails-q4-revenue-targets/)

### TeraWulf sale a buscar US$ 5.000 millones para un centro de datos de Anthropic con garantía de Google
*Viernes, 4 de diciembre de 2026.*

El campus de 401 megavatios en Kentucky tiene alquileres por unos US$ 19.000 millones a 20 años.

TeraWulf, una exminera de bitcoin reconvertida a centros de datos, prepara una emisión de unos US$ 5.000 millones en bonos de alto rendimiento, encabezada por Morgan Stanley, para construir un campus de 401 megavatios en Hawesville, Kentucky, sobre el predio de una vieja fundición de aluminio. Lo informó el Financial Times el 4 de diciembre. La empresa aportará además cerca de US$ 1.000 millones de capital propio.

El inquilino es Anthropic, con contratos a 20 años por unos US$ 19.000 millones. Google garantiza el alquiler hasta que Anthropic tenga una calificación crediticia de grado de inversión, algo que TeraWulf espera para 2028. La primera sala estaría lista a fines de 2027 y el resto en 2028; el constructor, Fluor, tiene plazos y un tope de costo. La operación todavía no tiene precio ni está cerrada.

Fuente: Dealroom (https://dealroom.co/news/178900-terawulf-plans-5b-bond-for-anthropic-site-backed-by-google-rent-guarante/); AI Weekly (https://aiweekly.co/alerts/terawulf-taps-morgan-stanley-for-5b-bond-sale-to-fund-401mw-kentucky-data)

### Baseten levanta US$ 3.000 millones y ya vale US$ 30.000 millones
*Jueves, 3 de diciembre de 2026.*

La empresa que ejecuta modelos de IA para terceros casi triplicó su valuación en seis meses.

Baseten, que alquila la infraestructura para poner en funcionamiento modelos de IA (lo que en la industria se llama inferencia), anunció el jueves 3 de diciembre una ronda Serie G de US$ 3.000 millones, en dos tramos: uno a una valuación de US$ 26.000 millones y otro a US$ 30.000 millones. La encabezaron Sands Capital y Altimeter Capital, con Nvidia, General Atlantic y CapitalG entre otros participantes.

Hace seis meses, en junio, había conseguido US$ 1.500 millones a valuaciones de US$ 11.000 y 13.000 millones. Según su comunicado, la facturación anualizada se triplicó desde entonces, los clientes existentes gastan más de cuatro veces lo que gastaban hace un año y el negocio corporativo creció seis veces en un trimestre. Entre sus clientes nombra a Canva, Cognition, Coinbase, Datadog y HubSpot. En total ya juntó más de US$ 5.000 millones desde 2019. Las cifras de crecimiento son de la empresa, que no publica ingresos absolutos.

Fuente: TechCrunch (vía Yahoo Finance) (https://finance.yahoo.com/technology/ai/articles/inference-startup-baseten-raises-3b-234946840.html); General Atlantic (comunicado de Baseten) (https://www.generalatlantic.com/media-article/baseten-raises-3-billion-to-help-companies-build-durable-intelligence/)

### Cognition, la de Devin, levanta US$ 3.000 millones y ya vale US$ 78.000 millones
*Jueves, 3 de diciembre de 2026.*

La valuación sube más de 60% en tres meses; sus ingresos anualizados pasaron de unos US$ 900 millones a más de US$ 1.400 millones.

Cognition, la empresa que desarrolla Devin, un agente que planifica, escribe, prueba y publica código con poca intervención humana, anunció el jueves 3 de diciembre una ronda de más de US$ 3.000 millones con una valuación de US$ 78.000 millones. Lideraron Founders Fund, General Catalyst, Lightspeed, Khosla Ventures y Avenir.

Según Reuters, la valuación es más de 60% superior a la de septiembre, cuando valía US$ 48.000 millones. En ese lapso, sus ingresos anualizados crecieron de casi US$ 900 millones a más de US$ 1.400 millones. Entre sus clientes figuran Nvidia, Goldman Sachs y Mercedes-Benz.

La empresa usará el dinero para sus Devin Bots, agentes que trabajan en equipo como compañeros, y para contratar especialistas en ciberseguridad: dice que una de cada cinco sesiones de sus usuarios tiene que ver con seguridad, y hace poco compró Corridor, que corrige vulnerabilidades. Parte de sus funciones corre sobre SWE-2.1, un modelo propio basado en el abierto Kimi K3, que según la compañía supera a modelos de frontera en algunas tareas; es una medición propia.

Fuente: SiliconANGLE (https://siliconangle.com/2026/12/03/cognition-raises-3b-in-funding-for-its-devin-vibe-coding-platform/); KFGO (Reuters) (https://kfgo.com/2026/12/03/ai-startup-cognition-valued-at-78-billion-in-3-billion-funding-round/)

### Salesforce supera lo esperado y sube otra vez su previsión del año
*Miércoles, 2 de diciembre de 2026.*

Facturó US$ 11.630 millones en el trimestre, 13% más, con la compra de Informatica sumando US$ 470 millones.

Salesforce presentó el miércoles 2 de diciembre los resultados del tercer trimestre de su año fiscal 2027, cerrado el 31 de octubre. Los ingresos llegaron a US$ 11.630 millones, 13% más que un año antes, e incluyen US$ 470 millones de Informatica, la empresa de datos que compró. La ganancia por acción ajustada fue de US$ 4,14, un 27% más. Contra el consenso que recopilaba TheStreet antes del anuncio, de US$ 11.460 millones y US$ 3,45 por acción, quedó arriba en las dos líneas.

Los ingresos comprometidos para los próximos doce meses (cRPO) sumaron US$ 33.600 millones, 14% más. La empresa elevó en US$ 75 millones el punto medio de su previsión anual, que ahora va de US$ 46.250 a 46.400 millones, aunque recortó su margen operativo contable al 20%. Para el cuarto trimestre espera entre US$ 12.140 y 12.290 millones.

El comunicado no da ingresos de Agentforce, su plataforma de agentes. Sí informa que Slackbot superó los dos millones de usuarios mensuales, 75% más que en el trimestre anterior, y que las llamadas a sus servidores MCP se multiplicaron por más de seis. También terminó una recompra acelerada de US$ 25.000 millones que retiró 133 millones de acciones, 14% de las que había en circulación. El dato flojo fue el flujo de caja libre: US$ 1.500 millones, 33% menos.

Fuente: Salesforce (formulario 8-K ante la SEC) (https://www.sec.gov/Archives/edgar/data/0001108524/000110852426000258/crm-q3fy27xexhibit991.htm); TheStreet (https://pro.thestreet.com/earnings/week/2026-11-30)

### Snowflake crece 45% en productos y su acción salta 8,6% fuera de hora
*Miércoles, 2 de diciembre de 2026.*

Elevó en US$ 162 millones su meta anual, aunque la ganancia por acción quedó debajo de lo esperado y el margen bruto bajó.

Snowflake informó el 2 de diciembre ingresos por productos de US$ 1.682 millones, 45% más que un año antes y casi US$ 89 millones arriba del techo que había previsto. Los ingresos totales fueron de US$ 1.735 millones, contra US$ 1.650 millones esperados por los analistas que sigue S&P Global. La ganancia ajustada por acción, de US$ 0,57, quedó debajo de los US$ 0,60 previstos.

Subió su meta anual de ingresos por productos de US$ 6.070 a 6.232 millones, un crecimiento del 39%. El margen bruto ajustado de productos cayó de 75,9% a 72,6%, algo que el comunicado no explica. Tiene 906 clientes que gastan más de US$ 1 millón al año, 32% más, y su asistente CoWork se usa en más de 8.500 cuentas. La acción subió 8,6% después del cierre, a US$ 324,50.

Fuente: StockAnalysis (https://stockanalysis.com/news/snow-q3-fy2027-earnings-forecast-raise/); Trend & Ticker (https://trendandticker.com/news/markets/software/2026-12-03/snowflake-snow-q3-product-revenue-45-percent-raises-target)

### Apple acusa a OpenAI de quedarse con 481 secretos comerciales y dice que es «la punta del iceberg»
*Lunes, 30 de noviembre de 2026.*

La demanda ampliada apunta a Tang Tan, jefe de hardware de OpenAI, y llega días después de una contrademanda de la empresa de ChatGPT.

Apple presentó el lunes 30 de noviembre ante un tribunal federal de San José una versión ampliada de su demanda contra OpenAI: ahora sostiene que le sacaron al menos 481 secretos comerciales, contra 104 en el escrito original. Dice que la cifra es «la punta del iceberg» y que espera descubrir más.

El centro del caso es Tang Tan, exvicepresidente de Apple que cofundó io con Jony Ive, empresa que OpenAI compró por US$ 6.500 millones, y hoy es su jefe de hardware. Según Apple, días antes de irse copió decenas de miles de archivos y su correo laboral a una MacBook Air personal, borró las marcas de confidencialidad y en mayo de 2025 los pasó a un disco externo antes de eliminarlos. Entre los archivos habría maquetas de productos futuros, costos por componente, presentaciones de precios y estrategia y evaluaciones de empleados. Apple afirma que una declaración jurada de Tan, en la que aseguraba haber borrado todo, es falsa.

OpenAI niega las acusaciones, dice que diseña hardware propio y aceptó no usar los archivos en disputa mientras dure el juicio. El 27 de noviembre contrademandó: acusa a Apple de recibir documentos suyos, entre ellos una guía de inspección de proveedores de 76 páginas, y de presionar a sus proveedores; atribuye las transferencias de Tan a una sincronización accidental de iCloud. La ampliación todavía necesita autorización del tribunal y sigue pendiente el pedido de medida cautelar de Apple. La acción de Apple bajó 0,73% el martes por la mañana, a US$ 351,42.

Fuente: Engadget (https://www.engadget.com/2331910/apple-claims-in-court-filing-that-openai-stole-481-trade-secrets/); Android Headlines (https://www.androidheadlines.com/2026/12/apple-openai-481-trade-secrets-lawsuit.html); GuruFocus, vía TradingView (https://www.tradingview.com/news/gurufocus:9dc5c9202094b:0-apple-stocks-move-lower-as-openai-lawsuit-expands-to-481-trade-secrets/)

### Jensen Huang declara ante el Congreso a una semana de volver al mando de Nvidia
*Martes, 1 de diciembre de 2026.*

Bajo juramento y a puertas cerradas, dijo que no creía que Alice Huang fuera una espía china; el jueves lo espera una audiencia pública en el Senado.

El director ejecutivo de Nvidia, Jensen Huang, se sentó el martes 1 de diciembre frente a los comités de Asuntos Exteriores y de China de la Cámara de Representantes, en una entrevista cerrada, bajo juramento y con transcripción, que aceptó bajo amenaza de citación. En el discurso inicial que había preparado, según AP, dijo que no creía que Alice Huang, con quien tuvo una relación, fuera una agente de inteligencia china, que nunca recibió una advertencia oficial sobre ella y pidió disculpas por sus relaciones extramatrimoniales.

Huang renunció a mediados de noviembre y fue restituido la semana pasada tras la intervención del presidente Donald Trump, una decisión criticada por legisladores de los dos partidos. El demócrata Jim Himes objetó que se excluyera al comité de Inteligencia y el jefe de la minoría, Hakeem Jeffries, lo llamó «obstrucción»; el presidente de la Cámara, Mike Johnson, dijo que la comparecencia era apropiada. El miércoles declara el abogado general de Nvidia, Tim Teter, y el jueves Huang enfrenta preguntas en público en el Comité Bancario del Senado. Los legisladores evalúan endurecer los controles a la exportación de chips en el paquete de defensa de fin de año.

Fuente: PBS NewsHour (AP) (https://www.pbs.org/newshour/politics/nvidias-jensen-huang-appears-for-questioning-on-capitol-hill); CBS News (https://www.cbsnews.com/live-updates/jensen-huang-nvidia-testimony-congress-senate-leadership-elections/)

### Nvidia obliga a las nubes extranjeras a demostrar dónde están sus chips y crea un jefe de cumplimiento
*Lunes, 30 de noviembre de 2026.*

A horas de que Jensen Huang declare ante el Congreso, la empresa hace obligatorio su software de rastreo para las neonubes fuera de Estados Unidos.

Nvidia anunció el lunes 30 de noviembre que las neonubes (empresas que alquilan capacidad de GPU) de fuera de Estados Unidos tendrán que usar Fleet Intelligence, su software de gestión de flotas, para verificar la identidad y la ubicación de los chips ante las auditorías de la Oficina de Industria y Seguridad del Departamento de Comercio. Según la empresa, la herramienta ya cubre más de 100.000 GPU de centros de datos. El anuncio no fija fecha de inicio, costo ni sanción para quien no la adopte, y no aclara si alcanza a los chips ya instalados.

También crea el cargo de director de cumplimiento, que responderá al director ejecutivo y al directorio (en mayo la empresa admitía no tener uno) y para el que todavía busca candidatos afuera. El jefe de seguridad pasa a reportar directo al director ejecutivo y se suma una vicepresidencia de inteligencia global y seguridad nacional con exfuncionarios.

El momento no es casual. Huang, reincorporado el 23 de noviembre tras once días fuera del cargo, declara hoy a puertas cerradas ante comités de la Cámara de Representantes y el jueves 3, en audiencia pública, ante el Comité Bancario del Senado, por el presunto desvío de chips a China a través de la singapurense Megaspeed. La acción subía 0,9% el lunes al mediodía, a US$ 151,83.

Fuente: The Company Chronicle (https://thecompanychronicle.com/story/nvidia-compliance-fleet-intelligence-chief-compliance-officer-november-30-2026); StockTitan (https://www.stocktitan.net/articles/nvidia-export-controls-fleet-intelligence-chip-location-2026)

### YouTube estudia vender su publicidad a través de rivales como The Trade Desk
*Viernes, 4 de diciembre de 2026.*

La acción de The Trade Desk saltó 8% por un cambio que rompería una regla que YouTube mantiene desde 2015.

YouTube conversa con empresas de tecnología publicitaria, entre ellas The Trade Desk, Yahoo y NBCUniversal, para que puedan comprar sus espacios de anuncios desde sus propias plataformas a partir del primer trimestre de 2027, según The Information. Desde 2015 los anunciantes sólo pueden hacerlo con las herramientas de Google, así que abrir el sistema implicaría compartir ingresos y parte de los datos de segmentación.

El motivo sería la desaceleración: los anuncios de YouTube crecieron 9% en el tercer trimestre, contra 13% en el segundo. La acción de The Trade Desk subió más de 8% el viernes, hasta unos US$ 16, aunque acumula una caída de 63% en un año y la empresa planea recortar 15% de su plantilla. Las charlas son preliminares y ninguna de las partes comentó.

Fuente: IBTimes Australia (https://www.ibtimes.com.au/youtube-ad-platform-report-boosts-trade-desk-shares-1879796); EMARKETER (https://www.emarketer.com/content/why-youtube-might-give-up-some-ad-revenues-data-court-outside-buyers)

### Un tribunal de apelaciones reabre la demanda de Raw Story contra OpenAI
*Viernes, 4 de diciembre de 2026.*

La Corte del Segundo Circuito permitió reformular el reclamo por haber borrado autores y títulos de las notas usadas para entrenar ChatGPT.

La Corte de Apelaciones del Segundo Circuito de Estados Unidos anuló el 4 de diciembre, por dos votos contra uno, el rechazo de la demanda que Raw Story y AlterNet presentaron contra OpenAI en febrero de 2024. Los medios acusan a la empresa de quitar los datos de autoría, título y condiciones de uso de miles de artículos antes de usarlos para entrenar ChatGPT, lo que la ley de derechos de autor digitales (DMCA) prohíbe.

La mayoría, con voto del juez Richard Wesley, consideró plausible que las herramientas de extracción de texto de OpenAI hicieran copias no autorizadas, lo que alcanza para que los medios puedan litigar; el juez Dennis Jacobs votó en contra. El fallo no decide si OpenAI violó la ley: el caso vuelve a un juzgado de Nueva York. OpenAI no hizo comentarios.

Fuente: Unite.AI (https://www.unite.ai/second-circuit-clears-amended-dmca-claim-against-openai-to-proceed/); AI Chat Daily (https://www.aichatdaily.com/ai-security/appeals-court-revives-raw-story-alternet-copyright-suit)

### Dos empresas chinas de IA frenan su salida a la bolsa de Hong Kong
*Viernes, 4 de diciembre de 2026.*

StepFun e Infinigence suspendieron los planes tras la caída del jefe del Partido Comunista en Shanghái.

StepFun e Infinigence, dos empresas de IA de Shanghái, frenaron sus planes de cotizar en Hong Kong, según dos fuentes citadas por Reuters el 4 de diciembre. La decisión llegó después de que el organismo anticorrupción chino anunciara el 24 de noviembre una investigación contra Chen Jining, jefe del partido en esa ciudad y miembro del Politburó.

El regulador bursátil revisa las inversiones tecnológicas ligadas a Chen, incluido un fondo municipal de US$ 2.200 millones, y ambas empresas recibieron apoyo de un inversor estatal de Shanghái. Reuters aclara que no encontró irregularidades en ellas; ninguna respondió consultas.

Fuente: The Standard (Reuters) (https://www.thestandard.com.hk/finance/article/350499/Chinese-AI-firms-halt-IPO-plans-after-Shanghai-party-chiefs-downfall); FourWeekMBA (https://fourweekmba.com/ai-stepfun-infinigence-halt-hong-kong-ipos-after-probe-report/)

### F5 compra Zenity por US$ 700 millones para proteger a los agentes de IA
*Jueves, 3 de diciembre de 2026.*

La israelí vigila lo que hacen los agentes dentro de las empresas; la operación cerraría en el primer semestre de 2027.

F5, conocida por sus equipos de redes y seguridad de aplicaciones, anunció el jueves 3 de diciembre la compra de la israelí Zenity por unos US$ 700 millones, sin caja ni deuda, más acciones para retener a los empleados. La pagará con efectivo y un préstamo de hasta US$ 500 millones, y espera cerrarla en su segundo trimestre fiscal de 2027, sujeto a aprobaciones.

Zenity controla qué hacen los agentes de IA con los permisos que les dan las empresas. «Los agentes ahora actúan con la autoridad de un empleado», justificó el CEO de F5, François Locoh-Donou. Con la compra, F5 subió su previsión de crecimiento de ingresos para el año fiscal a entre 9% y 10%. Calcalist había anticipado una cifra cercana a US$ 1.000 millones.

Fuente: SEC (F5, anexo 99.1) (https://www.sec.gov/Archives/edgar/data/0001048695/000104869526000080/exhibit991-december2026.htm); Calcalist (https://calcalistech.com/ctechnews/article/p8fg4zedh)

### La belga Aikido Security consigue US$ 370 millones y cuadruplica su valuación
*Jueves, 3 de diciembre de 2026.*

Con US$ 4.000 millones, pasa a ser una de las empresas de ciberseguridad más valiosas de Europa.

Aikido Security anunció el jueves 3 de diciembre una ronda Serie C de US$ 370 millones encabezada por PSG Equity, a una valuación de US$ 4.000 millones; hace pocos meses había levantado US$ 60 millones a US$ 1.000 millones. Entraron como nuevos inversores una subsidiaria del fondo soberano de Abu Dabi (ADIA), Headline, Macquarie y Teachers' Venture Growth.

La empresa, que vende herramientas de seguridad para equipos de desarrollo, dice que sus ingresos se quintuplicaron desde la ronda anterior y que la usan más de 200.000 equipos, entre ellos los de Toyota, Revolut y Lovable. Usará el dinero para sumar seguridad de nube y de equipos corporativos.

Fuente: SecurityWeek (https://www.securityweek.com/aikido-securitys-valuation-climbs-to-4b-with-370m-funding-round/)

### Kioxia recomprará hasta un cuarto de sus acciones mientras prepara su salida en Nueva York
*Viernes, 4 de diciembre de 2026.*

El fabricante japonés de memorias aprobó hasta ¥ 2,2 billones, unos US$ 13.700 millones.

Kioxia, uno de los mayores fabricantes de memoria flash del mundo, aprobó el jueves 4 de diciembre la recompra de hasta 400 millones de acciones, el 25% de las que están en circulación, por un máximo de ¥ 2,2 billones (unos US$ 13.700 millones), entre el 21 de diciembre y el 31 de marzo en la Bolsa de Tokio. A la vez presentó en forma confidencial ante la SEC el borrador para cotizar certificados de acciones (ADS) en Estados Unidos, sin fecha ni monto definidos.

La empresa explicó que usará las acciones recompradas para compensar la dilución de esa colocación. Su acción vale 9.743 yenes: subió 157% en el año, pero está 74% debajo del récord de junio.

Fuente: Traders Agency (https://tradersagency.com/blog/kioxia-authorizes-yen22-trillion-buyback-confidentially-files-for-us-ads-listing); Seoul Economic Daily (https://en.sedaily.com/world/2026/12/04/kioxia-to-buy-back-up-to-22-trillion-yen-in-shares-files)

### SentinelOne crece 22%, sube su previsión y su acción salta 14% fuera de hora
*Jueves, 3 de diciembre de 2026.*

La empresa de ciberseguridad facturó US$ 314,7 millones y anunció recompras por US$ 300 millones.

SentinelOne presentó el jueves 3 de diciembre su tercer trimestre fiscal, cerrado el 31 de octubre: ingresos de US$ 314,7 millones, 22% más que un año antes, e ingresos recurrentes anuales (ARR) de US$ 1.276 millones, 21% más. La ganancia ajustada fue de US$ 0,11 por acción; en términos contables todavía pierde US$ 0,12.

Elevó su previsión del año fiscal a US$ 1.209 millones de ingresos y aprobó un programa de recompra de acciones de US$ 300 millones. La directora financiera dijo que el trimestre superó la guía en todas las líneas. La acción subió 14% en las operaciones posteriores al cierre.

Fuente: SEC (SentinelOne, anexo 99.1) (https://www.sec.gov/Archives/edgar/data/0001583708/000158370826000062/sentineloneq327exhibit991.htm); News Minimalist (https://www.newsminimalist.com/articles/after-hours-moves-sentinelone-surges-guidewire-slumps-4554e5d0)

### DocuSign factura US$ 897 millones y vuelve a subir su meta del año
*Jueves, 3 de diciembre de 2026.*

Su plataforma de contratos con IA ya pesa 17,4% de los ingresos recurrentes; la acción sube 3% fuera de hora.

DocuSign informó el jueves 3 de diciembre ingresos trimestrales de US$ 896,9 millones, 9,6% más que un año antes, con una ganancia ajustada de US$ 1,25 por acción y un flujo de caja libre de US$ 330,7 millones. Su plataforma de gestión de acuerdos con IA (IAM) llegó a 17,4% del ARR total, desde 15,1% en julio.

Subió su previsión anual a entre US$ 3.513 y 3.515 millones de ingresos y espera que IAM cierre el año fiscal entre 19% y 20% del ARR. Anunció la compra de Suplari, sin monto, e integraciones con Mistral y con Claude. La acción subió 3% después del cierre.

Fuente: SEC (DocuSign, anexo 99.1) (https://www.sec.gov/Archives/edgar/data/0001261333/000126133326000108/q327ex-991er.htm); News Minimalist (https://www.newsminimalist.com/articles/after-hours-moves-sentinelone-surges-guidewire-slumps-4554e5d0)

### Business Insider despide a uno de cada cuatro empleados porque la IA le quita lectores
*Miércoles, 2 de diciembre de 2026.*

Las respuestas de los buscadores con IA reducen el tráfico; el medio se reorganiza alrededor de periodistas estrella y suscripciones.

Business Insider, propiedad del grupo alemán Axel Springer, recortará cerca de 25% de su personal, según un memo interno de su director ejecutivo, Christian Baesler, del miércoles 2 de diciembre. Alcanza también a empleados sindicalizados. En mayo ya había reducido 5% su redacción.

El medio atribuye el ajuste al cambio en el tráfico web por las respuestas de IA. La redacción se dividirá en «Profundidad», con temas especializados, y «Alcance», con noticias generales; habrá una suscripción premium en el primer trimestre. No informó cuántos puestos son.

Fuente: GV Wire (Reuters) (https://gvwire.com/2026/12/02/business-insider-to-cut-around-25-of-staff-as-ai-upends-web-traffic/)

### El bitcoin cae a su nivel más bajo en dos años por el temor a la IA que ataca el cifrado
*Jueves, 3 de diciembre de 2026.*

Tras la advertencia de la NSA, perdió 12% en un día y se liquidaron más de US$ 1.000 millones en posiciones apalancadas.

El bitcoin tocó el jueves 3 de diciembre su nivel más bajo en más de dos años, cerca de US$ 51.600, con una baja de alrededor de 12% en 24 horas, según Euronews. El ether cayó 7%, a unos US$ 1.545, y en cuatro horas se liquidaron más de US$ 1.000 millones en apuestas alcistas apalancadas, según CoinGlass.

El detonante fue la advertencia de la NSA del miércoles, que pidió acelerar el paso a criptografía poscuántica después de que laboratorios de IA reportaran hallazgos sobre la seguridad de parte del cifrado. La misma declaración oficial aclaró que no hay una amenaza inmediata y generalizada.

Fuente: Euronews (https://www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography)

### Aries Global consigue US$ 500 millones para comprar empresas de software y rehacerlas con IA
*Martes, 1 de diciembre de 2026.*

La financiación la lidera un fondo de General Catalyst que cobra con una parte de los ingresos, sin quedarse con acciones.

Aries Global, con sede en Londres, anunció el 1 de diciembre US$ 500 millones del Customer Value Fund de General Catalyst. Según TechCrunch, citado por AI.info, el fondo no toma acciones: se queda con una parte de los ingresos de las empresas que se compren. Aries ya adquirió más de diez compañías, entre ellas la francesa IS Decisions, con facturación anual recurrente de US$ 15 a 20 millones cada una.

Su director ejecutivo, Michael Mitterlehner, dijo que negocia la compra de una empresa de US$ 250 millones anuales. La cofundó en 2024 con Thibaut Ceyrolle, que armó el negocio europeo de Snowflake, y tiene más de 400 empleados.

Fuente: AI.info (https://ai.info/news/aries-global-500-million-general-catalyst-ai-acquisitions)

### Apple paga para que las noticias de AP lleguen a las respuestas de Siri
*Lunes, 30 de noviembre de 2026.*

La agencia firmó un acuerdo comercial, sin monto público; Siri con IA sigue en beta y no está en la Unión Europea.

The Associated Press informó el 30 de noviembre un acuerdo comercial con Apple para que sus noticias aparezcan en las respuestas de Siri con IA, con enlaces a la fuente. Entre los primeros medios figuran también BBC, CNN, The Atlantic, The Guardian y The Washington Post. El servicio está en beta, funciona en español entre otros cinco idiomas, requiere iOS o macOS 27.2 y no está disponible en la Unión Europea en iPhone.

Fuente: AI.info (https://ai.info/news/ap-news-available-apple-siri-ai)

### Marvell factura un récord de US$ 3.155 millones de la mano de los centros de datos
*Martes, 1 de diciembre de 2026.*

Los ingresos crecieron 52% y la empresa prevé US$ 3.900 millones para el trimestre que viene; la acción subió 6%.

Marvell Technology informó el martes 1 de diciembre ingresos récord de US$ 3.155 millones en el tercer trimestre de su año fiscal 2027, 52% más que un año antes y apenas por encima del punto medio de su propia previsión. El negocio de centros de datos aportó US$ 2.650 millones, con una suba de 75%, mientras comunicaciones y otros cayó 9%, a US$ 504,8 millones.

La ganancia ajustada fue de US$ 1,11 por acción, contra US$ 0,76 un año antes. Para el cuarto trimestre espera US$ 3.900 millones, con un margen de 5% hacia arriba o hacia abajo, y volvió a subir su previsión de ingresos para el año fiscal 2028. Sobre la compra de Lumentum, acordada en noviembre con pago en acciones, informó que presentó el formulario S-4 y apunta a cerrarla antes de fines de 2027. La acción terminó el martes en US$ 153,67, con una suba de 6,03%.

Fuente: Marvell (comunicado) (https://investor.marvell.com/_assets/_ac63ce90d1ff746d1c2ef175708539b7/marvell/news/2026-12-01_Marvell_Technology_Inc_Reports_Third_Quarter_of_1045.pdf); Gotrade (https://www.heygotrade.com/en/news/marvell-q3-fiscal-2027-revenue-results/)

### MongoDB supera su previsión y sube la meta del año a más de US$ 3.055 millones
*Martes, 1 de diciembre de 2026.*

Atlas, la base de datos en la nube, creció 29% y ya es casi cuatro de cada cinco dólares de ingresos.

MongoDB facturó US$ 781,7 millones en el tercer trimestre de su año fiscal 2027, 24% más que un año antes y US$ 20,7 millones por encima del techo de lo que había anticipado en septiembre. Atlas, su servicio en la nube, creció 29% y aportó US$ 605,4 millones, el 77% del total.

Pasó a ganancia operativa contable, US$ 34,1 millones contra una pérdida de US$ 18,4 millones, y la ganancia ajustada por acción fue de US$ 1,68, sobre una guía de US$ 1,57 a 1,61. Los ingresos comprometidos a futuro crecieron 55%, a US$ 1.539 millones. Elevó la previsión anual a entre US$ 3.055 y 3.060 millones, desde US$ 2.990 a 3.030 millones, y recompró acciones por US$ 125 millones. En noviembre compró Firebolt por unos US$ 164 millones.

Fuente: MongoDB (comunicado) (https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial); Trend & Ticker (https://trendandticker.com/news/markets/software/2026-12-02/mongodb-mdb-q3-beat-raises-full-year-revenue-guide)

### Kepler recauda US$ 430 millones para su red de datos en el espacio
*Lunes, 30 de noviembre de 2026.*

La canadiense, que conecta satélites con enlaces ópticos, ya levantó más de US$ 650 millones y tiene a ministerios de Defensa entre sus clientes.

Kepler Communications, de Toronto, cerró una ronda serie D de US$ 430 millones (C$ 615 millones) encabezada por Georgian, con el Canada Infrastructure Bank, Export Development Canada y BDC entre los participantes. La empresa no informó su valuación; BetaKit la ubica por encima de US$ 1.000 millones.

Kepler lanzó 33 satélites y tiene en operación desde enero el primer tramo de su red óptica, que retransmite datos entre satélites. Dice que este año multiplicó por diez sus ingresos, sin dar la cifra. Cerca de 30% de sus más de 20 clientes son ministerios de Defensa y otro tanto agencias espaciales como la NASA y la ESA. La próxima generación, con terminales pensadas para hasta 100 Gbps, despegará en 2028.

Fuente: Payload (https://payloadspace.com/kepler-raises-430m-series-d-as-sovereign-demand-grows/); New Space Economy (https://newspaceeconomy.ca/2026/11/30/kepler-430-million-series-d-space-data-network/)

### El Cyber Monday apunta a un récord de hasta US$ 15.600 millones
*Lunes, 30 de noviembre de 2026.*

A las 17 de Nueva York ya se habían gastado US$ 8.700 millones online, 8,7% más que hace un año, según Adobe.

Adobe Analytics subió su pronóstico para el Cyber Monday a entre US$ 15.200 y 15.600 millones de gasto online en Estados Unidos, desde los US$ 15.100 millones que esperaba antes: sería el día de compras por internet más grande de la historia del país. A las 17, hora del este, el gasto ya sumaba US$ 8.700 millones, 8,7% más que un año antes.

Para toda la Cyber Week, los cinco días desde el Día de Acción de Gracias, la estimación pasó a entre US$ 48.200 y 48.600 millones. El pago en cuotas de «comprá ahora, pagá después» movía US$ 1.090 millones, 5,3% más, y Adobe espera que las visitas que llegan desde herramientas de IA crezcan 88%. El dato final del día se conocerá hoy.

Fuente: GSM Global News (https://gsmglobalnews.com/article/d20261130-gap2227-adobecm1.html)

### Los creadores de Nuvia vuelven con Nuvacore, que ya vale US$ 2.200 millones
*Lunes, 30 de noviembre de 2026.*

La empresa de procesadores para centros de datos cierra una ronda de más de US$ 200 millones liderada por Coatue, con Arm como inversor.

Nuvacore, fundada por Gerard Williams, John Bruno y Ram Srinivasan —los ex Apple que en 2021 vendieron Nuvia a Qualcomm por US$ 1.400 millones—, anunció el 30 de noviembre una ronda serie A de más de US$ 200 millones liderada por Coatue, que la valúa en más de US$ 2.200 millones. Arm entra como inversor estratégico, aunque desde marzo vende su propio procesador para centros de datos; Sequoia había liderado la ronda semilla.

Nuvacore diseña un procesador eficiente para cargas de IA, todavía en una etapa muy temprana: Williams habla de un primer chip «en unos pocos años». Tiene unos 140 empleados. Las fuentes difieren en un punto: TechCrunch da la ronda por recaudada y Moor Insights dice que se está terminando de cerrar. En octubre, Reuters había informado que buscaba una valuación de unos US$ 2.500 millones.

Fuente: TechCrunch (https://finance.yahoo.com/technology/ai/articles/next-gen-cpu-startup-nuvacore-141143202.html); Moor Insights & Strategy (https://moorinsightsstrategy.com/field-notes/nuvacores-200-million-plus-series-a-lines-up-coatue-and-arm-behind-a-clean-sheet-datacenter-cpu-core/)

### Riverlane recauda US$ 140 millones para corregir errores cuánticos, con Nvidia y AMD
*Lunes, 30 de noviembre de 2026.*

La británica pasa a valer más de US$ 1.200 millones.

La británica Riverlane, que desarrolla sistemas para corregir en tiempo real los errores de las computadoras cuánticas, cerró una serie D de US$ 140 millones liderada por Planet First Partners, con Nvidia, AMD Ventures, Rigetti y Fidelity International, entre otros. Tras la operación vale más de US$ 1.200 millones. Usará el dinero en Deltaflow, su hardware, y Deltakit, su software, y para crecer en Estados Unidos y Asia. La empresa asegura que su decodificador responde en menos de 20 microsegundos y que la tolerancia a fallas podría llegar en 2028 o 2029: son afirmaciones propias, sin verificación externa.

Fuente: The Quantum Insider (https://thequantuminsider.com/2026/11/30/riverlane-raises-140-million-series-d-funding/)

### Microchip separa su negocio de centros de datos y lo sacará a la bolsa
*Lunes, 30 de noviembre de 2026.*

PMC Solutions funcionará sola desde el 1 de abril de 2027; la empresa también mejoró su previsión de ventas.

Microchip Technology anunció que escindirá su unidad de centros de datos —conmutadores PCIe y controladores de almacenamiento y de memoria— como PMC Solutions, que operará de forma independiente desde el 1 de abril de 2027 bajo la dirección de Brian McCarson. Planea una oferta pública inicial dentro de 12 a 18 meses y quedarse con al menos 80%. Según Dataconomy, la unidad facturó US$ 302,7 millones en 2025 y espera unos US$ 500 millones en 2026.

A la vez, Microchip mejoró su previsión para el trimestre que termina en diciembre: ventas entre 1% abajo y 1% arriba del trimestre anterior, contra el rango de 3% abajo a 1% arriba que había dado el 5 de noviembre. La acción había cerrado el viernes en US$ 60,37.

Fuente: Dataconomy (https://dataconomy.com/2026/11/30/microchip-to-spin-off-data-center-unit-plans-pmc-solutions/); Blockonomi (https://blockonomi.com/microchip-technology-mchp-raises-q3-sales-outlook-and-plans-pmc-solutions-spin-off/)

### Meta evita una multa europea con denuncias de contenido ilegal en dos clics
*Lunes, 30 de noviembre de 2026.*

La Comisión Europea volvió obligatorios sus compromisos para Facebook e Instagram; tiene cuatro meses para aplicarlos.

La Comisión Europea hizo vinculantes el 30 de noviembre los compromisos de Meta bajo la Ley de Servicios Digitales. Denunciar contenido ilegal en Facebook e Instagram pasará a requerir dos clics, contra los 11 a 20 actuales, con datos precargados y menús por categoría en lugar de explicaciones legales; las apelaciones tendrán un cuadro de texto y hasta tres adjuntos. No hay multa ni admisión de infracción, y Bruselas puede reabrir el caso si Meta incumple. Siguen abiertas otras investigaciones, como las de publicidad engañosa y desinformación.

Fuente: Captain Compliance (https://captaincompliance.com/news/meta-dsa-commitments-notice-and-action-complaints/)

### Wall Street cerró su mejor semana desde abril de 2025, con los chips al frente
*Viernes, 27 de noviembre de 2026.*

El Nasdaq ganó 6,68% en cinco ruedas y la suba siguió esta madrugada en Asia.

En la rueda corta del viernes posterior al Día de Acción de Gracias, el S&P 500 subió 1,61% y terminó en 7.297,49 puntos, con lo que acumuló 5,6% en la semana, la mejor desde abril de 2025. El Nasdaq Compuesto cerró en 24.129,50, con 2,31% en el día y 6,68% en la semana, empujado por los fabricantes de chips tras la vuelta de Jensen Huang a Nvidia. El Dow Jones superó los 50.700 puntos.

El rebote llegó a Asia: esta madrugada el Nikkei japonés subía 1,64% y el ASX australiano 1,11% en las primeras operaciones. La semana trae datos que pueden moverlo todo: el viernes 4 sale el informe de empleo de noviembre, y la Reserva Federal se reúne el 8 y 9 de diciembre.

Fuente: FXEmpire (https://fxempire.com/forecasts/article/the-week-ahead-jobs-report-tests-sp-500-index-rebound-1648021); JournalArta (https://journalarta.com/en/2026/11/30/asia-stock-market-today-nikkei-and-asx-200-climb-after-wall-street-rally); Gotrade (https://www.heygotrade.com/en/news/weekly-economic-outlook-2026-11-30/)

### Cierra Rocket, la rival india de Lovable y Replit
*Domingo, 29 de noviembre de 2026.*

La plataforma para crear aplicaciones con IA dejará de funcionar el 31 de diciembre, después de que sus inversores cancelaran una ronda.

Rocket avisó a sus usuarios que descarguen sus datos antes del 31 de diciembre, cuando apagará el servicio, y ya no acepta compras nuevas. Según TechCrunch, los inversores cancelaron una ronda de financiamiento después de que su director ejecutivo, Vishal Virani, sufriera un problema de salud a fines de septiembre; un vocero admitió que les quedaban «un par de meses» de caja.

La empresa había levantado US$ 15 millones en septiembre de 2025, en una ronda liderada por Salesforce Ventures, y decía tener más de 400.000 usuarios y US$ 4,5 millones de ingresos anuales recurrentes. El sitio Moneycontrol informó diferencias en la revisión de esos números, algo que Rocket niega.

Fuente: TechCrunch (https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/)

### Xiaomi gana 68% menos y el auto eléctrico deja de salvarla
*Martes, 24 de noviembre de 2026.*

Las ventas de autos en China cayeron 20% y los envíos de teléfonos, 29%, en medio de la escasez de memoria.

Xiaomi informó la semana pasada una caída de 68% interanual en su ganancia, arrastrada por una baja de 20% en la venta de autos eléctricos en China, según The Daily Upside sobre la base de un análisis de Bloomberg. El mercado chino de autos eléctricos vendió cerca de 22% menos en los primeros tres trimestres.

Los teléfonos tampoco ayudan: los envíos del trimestre bajaron 29%, de 43,3 a 30,7 millones de unidades, en un mercado mundial que se achicó 20% por el encarecimiento de la memoria, según Omdia citada por The Korea Herald. Xiaomi subió casi 40% su precio promedio, a 1.486 yuanes, pero su margen en celulares cayó a 9,2%. La empresa planea entrar al mercado alemán de autos en la segunda mitad del año próximo.

Fuente: The Daily Upside (https://www.thedailyupside.com/industries/electric-vehicles/chinas-ev-market-is-finally-out-of-juice/); The Korea Herald (https://www.koreaherald.com/article/10950486)

### Method Security recauda US$ 140 millones para defensa cibernética con IA
*Jueves, 3 de diciembre de 2026.*

La fundaron exoperadores cibernéticos del gobierno de Estados Unidos y ya trabaja para el Departamento de Guerra.

Method Security anunció el jueves 3 de diciembre una ronda Serie B de US$ 140 millones a una valuación de US$ 1.400 millones, encabezada por el inversor Elad Gil y Thrive Capital. La empresa, creada en 2023 por exoperadores cibernéticos del gobierno estadounidense, dice que su sistema está desplegado en empresas de la lista Fortune 100, el gobierno de Estados Unidos y el Departamento de Guerra, pero no nombra clientes ni publica ingresos. Antes había levantado US$ 26 millones.

Fuente: Method Security (https://www.method.security/blog/series-b); The Next Web (https://thenextweb.com/news/method-security-140m-series-b-1-4b-valuation-thrive-elad-gil)

### Waymo negocia una venta de acciones de empleados que la valuaría en US$ 140.000 millones
*Jueves, 3 de diciembre de 2026.*

Blackstone y Sequoia encabezarían la operación, de unos US$ 500 millones.

Waymo, la empresa de autos sin conductor de Alphabet, analiza una venta de unos US$ 500 millones en acciones de sus empleados que la valuaría en alrededor de US$ 140.000 millones, informó Bloomberg el jueves 3 de diciembre citando fuentes al tanto. En febrero había levantado US$ 16.000 millones a US$ 126.000 millones. Blackstone y Sequoia negocian encabezarla; la operación no arrancó y las condiciones pueden cambiar. Ninguna de las partes quiso comentar. Waymo opera en 15 mercados de Estados Unidos y en noviembre suspendió sus recorridos por autopista.

Fuente: Transport Topics (Bloomberg) (https://www.ttnews.com/articles/waymo-share-sale-140b-value)

### Guidewire se hunde 15% y UiPath 9% después de presentar resultados
*Jueves, 3 de diciembre de 2026.*

Pesaron las previsiones: también bajaron Veeva y Samsara, pese a superar lo esperado.

La ronda de balances del jueves dejó caídas en el software. Guidewire, que hace sistemas para aseguradoras, perdió 15% fuera de hora por una previsión de ingresos débil; UiPath cayó 9% por su guía para el cuarto trimestre, aunque el tercero fue bueno. Veeva bajó 7% pese a superar las estimaciones y Samsara 2%. Las cifras de cada empresa no figuran en la fuente consultada.

Fuente: News Minimalist (https://www.newsminimalist.com/articles/after-hours-moves-sentinelone-surges-guidewire-slumps-4554e5d0)

### Mint Security sale a la luz con US$ 35 millones para controlar a los agentes de programación
*Martes, 1 de diciembre de 2026.*

La ronda la lideran Accel y Dell Technologies Capital; su producto vigila Cursor, Claude Code y Claude Cowork.

Mint Security, fundada en 2025 por Or Sagy y Tomer Shanny, anunció el 1 de diciembre US$ 35 millones en total, con una serie A de US$ 27 millones liderada por Accel y Dell Technologies Capital. Tiene unos 30 empleados y varias decenas de clientes, entre ellos McAfee, según el fondo de Dell.

Fuente: AI.info (https://ai.info/news/mint-security-35-million-ai-agent-controls)

### Petual levanta US$ 25 millones para automatizar auditorías con agentes
*Martes, 1 de diciembre de 2026.*

Iconiq encabezó la serie A; la empresa ya suma US$ 45 millones y más de 50 clientes.

Petual, de San Francisco, usa agentes de IA que preparan las pruebas de control interno que exige la ley Sarbanes-Oxley para que los auditores las revisen. Anunció el 1 de diciembre una serie A de US$ 25 millones, aunque Fortune informó que cerró en julio. Andreessen Horowitz y First Round también pusieron dinero. La mejora de eficiencia de 68% a 80% que promete es un dato de la empresa.

Fuente: AI.info (https://ai.info/news/petual-raises-25-million-ai-audit-testing)

### GitLab crece 20% y tiene su mejor trimestre de contratos
*Martes, 1 de diciembre de 2026.*

GitLab informó ingresos de US$ 293,6 millones en el tercer trimestre fiscal, 20,2% más que un año antes y 4,1% sobre su previsión, según su director financiero. La empresa habló de un récord de contratos, con el ARR neto nuevo creciendo 56%, y de una retención neta de 119%. Perdió US$ 19,5 millones en términos contables, pero ganó US$ 0,24 por acción ajustado. Para el año espera entre US$ 1.156 y 1.158 millones.

Fuente: Yahoo Finanzas (Business Wire) (https://finance.yahoo.com/markets/stocks/articles/gitlab-reports-third-quarter-fiscal-210500415.html)

### El negocio de los newsletters pierde velocidad
*Domingo, 29 de noviembre de 2026.*

Substack crece menos y Beehiiv no llegó a su meta de ingresos del tercer trimestre, según The Wall Street Journal.

El crecimiento de los ingresos de Substack se desacelera y la empresa estaría gastando los US$ 100 millones de su ronda Serie C de 2025, según el Journal, resumido por TechCrunch. Su competidora Beehiiv no alcanzó su objetivo de ingresos del tercer trimestre. Uno de los fundadores de Substack, Hamish McKenzie, mencionó conversaciones con Elon Musk, y Microsoft habría mostrado interés. La tasa de apertura promedio bajó de 34% a 33% desde comienzos de 2025, según Omeda.

Fuente: TechCrunch (https://techcrunch.com/2026/11/29/is-the-newsletter-business-slowing-down/)

## Claude Tips de la semana

### Frená los comandos que una skill ejecuta al cargarse
*Claude Code · Visto en AI Parabellum, que lo probó; confirmado en el registro de cambios*

La versión 2.1.332 de Claude Code, del 24 de noviembre, sumó el evento de hook PreSkillShellCommand: corre antes de cada comando de terminal incrustado (la sintaxis !`…`) que una skill o un comando ejecuta al cargarse, y puede bloquearlo. AI Parabellum lo probó el 30 de noviembre y publicó un ejemplo.

Importa porque esos comandos no son llamadas a herramientas: un hook PreToolUse no los ve. Si instalás skills de terceros, es la forma de que ninguna corra algo peligroso sin que te enteres.

1. Actualizá con «claude update» y confirmá la 2.1.332 o posterior; en versiones viejas, nombrar el evento abre un aviso.
2. En .claude/settings.json, agregá en «hooks» una entrada «PreSkillShellCommand» con «matcher»: «Bash» y un script tuyo que devuelva «deny» si el comando contiene, por ejemplo, «rm -rf».
3. Probalo con una skill inofensiva cuyo cuerpo sea !`echo 'rm -rf'`: al invocarla verás «Not run» en lugar de la salida.
4. Copiá el mismo script en PreToolUse para cubrir los dos caminos; un filtro por texto no atrapa variantes como «rm -fr».

### Pasale a Claude Code la lista de herramientas en un solo valor
*Claude Code · Visto en Neomanex; confirmado en el registro de cambios oficial*

La versión 2.1.333 de Claude Code, del 30 de noviembre, cambió cómo lee las opciones --allowedTools y --tools: si la lista llega partida en varios valores, en algunos casos Claude Code ahora se niega a arrancar. Neomanex lo marcó ese día como lo primero a revisar.

Importa si usás claude -p en scripts, tareas programadas o GitHub Actions: tras una actualización automática, un flujo que ayer andaba puede quedar parado.

1. Buscá en tus scripts y archivos de CI las llamadas que usan «--allowedTools» o «--tools».
2. Reemplazá formas como «--allowedTools Read Edit Write» por un único valor entre comillas: «--allowedTools "Read,Edit,Write"».
3. Actualizá con «claude update» y corré el script una vez a mano antes de dejarlo solo.

### Elegí cuándo compacta Claude Code con /autocompact
*Claude Code · Visto en Classmethod DevelopersIO; confirmado en el registro de cambios oficial*

La versión 2.1.334 de Claude Code, del 1 de diciembre, cambió el ajuste automático de compactación: en la mayoría de los modelos con contexto de un millón de tokens, ahora resume la conversación cerca de los 400.000, también en claude -p y en el SDK. Sumó además una fila «Auto-compact window» en /config para ver y cambiar ese tamaño.

Compactar antes ahorra tokens y mantiene la sesión ágil, pero en tareas largas puede hacer perder detalles. Ahora podés elegir el punto según el trabajo.

1. Actualizá con «claude update» y escribí «/autocompact» para ver el tamaño actual.
2. Para volver a la ventana completa en una sesión larga, escribí «/autocompact 1M»; también se cambia desde «/config».
3. En scripts, pasalo al arrancar: «claude -p --autocompact 1M "…"». Ojo: más contexto consume más tokens.

### Sumá un conector a claude.ai desde la terminal
*Claude Code · Visto en Havoptic; confirmado en el registro de cambios oficial*

La versión 2.1.335 de Claude Code, del 3 de diciembre, agregó «claude mcp add --web»: registra un servidor MCP remoto como conector de claude.ai sin pasar por la configuración web. Está disponible en los planes pagos.

Sirve si ya usás un servidor MCP en la terminal y lo querés también en el chat, en la app de escritorio o en el celular, donde aparece entre los conectores con la etiqueta «Personalizado».

1. Actualizá con «claude update» y revisá las opciones con «claude mcp add --help».
2. Agregá «--web» al comando con que sumás el servidor remoto, con su nombre y su URL.
3. En claude.ai, activalo en cada chat desde el botón «+», Conectores. Ojo: es un servicio no verificado; revisá qué permisos le das. En planes Team o Enterprise lo agrega un administrador.

### Dale más paciencia a WebFetch en páginas lentas
*Claude Code · Visto en Claude Updates y AI Daily (rclabs)*

La versión 2.1.336 de Claude Code, del jueves 3 de diciembre, hizo que WebFetch se rinda si una página pasa 30 segundos sin mandar datos, y sumó la variable CLAUDE_CODE_​WEBFETCH_​SILENCE_MS para cambiar ese límite (con 0 se desactiva).

Sirve con intranets o servidores lentos que ahora quedan cortados; al revés, bajarlo evita esperar a un sitio colgado.

1. Actualizá con «claude update».
2. Antes de abrir Claude Code, ejecutá «export CLAUDE_CODE_​WEBFETCH_​SILENCE_MS=90000» para esperar 90 segundos.
3. Para volver al valor normal, «unset CLAUDE_CODE_​WEBFETCH_​SILENCE_MS». Usá 0 sólo con sitios de confianza.

### Instalá un plugin de Claude Code pegando la dirección de su repositorio
*Claude Code · Visto en AI Agent News y KongchangAI*

La versión 2.1.337 de Claude Code, del viernes 4 de diciembre, hizo que el comando /plugin install acepte directamente una dirección de Git: git@…, https://… o la forma corta usuario/repositorio de GitHub. El plugin queda instalado y activo en un paso, sin agregar antes un catálogo.

Sirve para probar el plugin que alguien compartió en un foro o en un README sin pasos intermedios.

1. Actualizá con «claude update».
2. Dentro de Claude Code, escribí «/plugin install usuario/repositorio» o pegá la URL https:// del repositorio.
3. Revisalo con «/plugin»: ahí figuran sus skills y cuánto contexto ocupan.
4. Instalá sólo repositorios de confianza: un plugin puede ejecutar comandos en tu equipo.

### Hacé clic en una ruta para ver el archivo al lado del chat
*Claude Code · Visto en Claude Updates, Classmethod y AI Daily*

La versión 2.1.335 de Claude Code, publicada entre el 2 y el 3 de diciembre, sumó «click to view»: en pantalla completa, fuera de VS Code, dentro de un repositorio Git y con una ventana de al menos 110 columnas, un clic sobre la ruta de un archivo en una respuesta o en una línea de herramienta lo abre junto al chat, en la línea mencionada.

Sirve para revisar lo que Claude cita o modifica sin cambiar de ventana. La misma versión agregó autocompletado con Tab para los argumentos de /model, /effort y /mcp.

1. Actualizá con «claude update».
2. Abrí Claude Code en pantalla completa, dentro de tu repositorio, con la terminal ensanchada a 110 columnas o más.
3. Pedí algo como «mostrame dónde se valida el login» y hacé clic en la ruta con número de línea que aparece en la respuesta.
4. Si no pasa nada, revisá el ancho: por debajo de 110 columnas o fuera de un repositorio Git la función no se activa.

## Dólar oficial en la semana (Banco Nación, cierre)

- Viernes, 27 de noviembre de 2026: compra $ 1.575,00, venta $ 1.625,00
- Lunes, 30 de noviembre de 2026: compra $ 1.580,00, venta $ 1.630,00
- Martes, 1 de diciembre de 2026: compra $ 1.590,00, venta $ 1.640,00
- Miércoles, 2 de diciembre de 2026: compra $ 1.590,00, venta $ 1.640,00
- Jueves, 3 de diciembre de 2026: compra $ 1.595,00, venta $ 1.645,00
- Viernes, 4 de diciembre de 2026: compra $ 1.595,00, venta $ 1.645,00

Variación de la venta en el período: +1,23%.

## Lo que viene

- 9 dic: Vence la prórroga de Nvidia para su 10-Q.
- 10 dic: Huang declara ante la comisión de Inteligencia.
- 21 dic: Kioxia empieza a recomprar acciones.
- 15 mar 2027: Chrome bloquea certificados con claves P-256.
- lun 7 dic: No laborable. Vence el plazo de la CISA para Azure y PingIDM.
- mar 8 dic: Feriado. Sin cotización hasta el miércoles.
- 1 ene 2027: California exige atención humana en 15 minutos.
- 1.er sem. 2027: Anthropic y OpenAI terminan su cambio de cifrado.
