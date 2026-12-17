# Guion · Frontier engineering. ¿Ingeniería de frontera?

Generado desde `index.html` (notas del orador). Los pasos indican qué elemento de la diapositiva se revela al avanzar.

## 1. Frontier engineering
*MeetUp México* · 1 min (acumulado 1)

Hola a todos, bienvenidos al MeetUp México y gracias por estar aquí. Hoy vamos a hablar de frontier engineering. Y sí, el título lleva signos de interrogación a propósito: es un término que apareció en 2026 en ofertas de empleo, anuncios de grandes consultoras y guías de herramientas, y cada quien lo usa a su manera.

Mi objetivo es que salgan de aquí pudiendo contestar tres preguntas. ¿Qué es? ¿Es lo mismo que un Forward Deployed Engineer? ¿Y cómo se practica?

> **Tip:** Empieza sin prisa. Pausa de dos segundos después del título y sonríe con el «¿Ingeniería de frontera?»: es una pregunta genuina. Antes de empezar: pantalla completa (F), cronómetro (T) y abre la vista del presentador (S).

## 2. Alex
*Acerca de mí* · 1 min (acumulado 2)

Soy Alex, DevOps Lead y Platform Engineer. Trabajo con Kubernetes, AWS, CI/CD y Terraform, y participo en comunidades como Kiro Ambassador, AWS Community Builder e IBM Champion.

Les cuento esto porque mi mirada es la de operación y entrega: la parte donde el código tiene que llegar a producción y mantenerse vivo. Y de eso va esta charla, de qué pasa cuando metemos agentes de IA en ese camino.

> **Tip:** Máximo un minuto. No leas la diapositiva. Si tienes una anécdota propia de producción con IA, este es el lugar para una frase corta que dé credibilidad.

## 3. Agenda
*Qué vamos a ver* · 1 min (acumulado 3)

Esta es la ruta. Empezamos mirando de dónde venimos: cómo evolucionó el desarrollo backend y frontend, porque sin eso no se entiende qué cambia. Luego vemos qué se está rompiendo cuando los agentes trabajan sin control, con casos reales y fechados.

Con ese dolor sobre la mesa explico por qué aparece este rol, repasamos al Forward Deployed Engineer y resolvemos la pregunta del título. Después entramos a la anatomía de la disciplina, la llevamos al desarrollo de software y cerramos con riesgos, carrera y un ejercicio.

**[paso 1]** Y les dejo una pregunta guía para toda la charla: ¿dónde está la frontera entre lo que un modelo puede hacer y lo que una organización le deja hacer? Si al final pueden ubicar esa línea en su propio trabajo, la charla cumplió.

> **Tip:** Cuenta la agenda en 20 segundos; no la recites completa. La pregunta guía es lo que quieres que recuerden.

## 4. Cómo evolucionó el desarrollo backend y frontend
*1 · De dónde venimos* · 1.5 min (acumulado 4.5)

Empecemos por el principio, y rápido. Hace unos veinte años lo normal era un monolito: el servidor generaba las páginas, había una sola aplicación y un solo despliegue. Pocas piezas, fáciles de razonar, pero lentas de cambiar.

**[paso 1]** Después la web se volvió aplicación. El navegador ejecuta la interfaz, lo que llamamos SPA, y habla con una API. Ahí frontend y backend se separan, cada uno con su equipo, y el contrato entre ambos pasa a ser la API.

**[paso 2]** Luego llegó la nube, y con ella contenedores, Kubernetes, DevOps, infraestructura como código, CI/CD y microservicios. Entregamos más seguido, pero con muchas más piezas móviles.

**[paso 3]** Y hoy tenemos el desarrollo full-stack moderno: frameworks que cruzan ambos lados, backend como servicio, como Supabase o Firebase, y serverless. Con muy poco código tienes un backend entero.

> **Pregunta:** ¿En qué etapa empezaron a trabajar ustedes? (que levanten la mano)

> **Tip:** Es una simplificación y lo dice la fuente de la lámina: las eras se solapan. Mantén esta diapositiva en 90 segundos. La interacción rompe el hielo.

> **Transición:** Cada salto resolvió un problema. Veamos cuál, y qué problema nuevo trajo.

## 5. Cada salto resolvió un cuello de botella y creó otro
*1 · De dónde venimos* · 1.5 min (acumulado 6)

Esta tabla es mi síntesis, no una cita. La idea: cada salto resolvió un cuello de botella y creó otro. Separar frontend y backend desbloqueó a los equipos, pero nos dejó contratos de API que mantener.

**[paso 1]** La nube y la infraestructura como código acabaron con la espera de servidores, pero ahora un error de configuración se replica a escala.

**[paso 2]** DevOps y CI/CD nos permitieron entregar todos los días, y a cambio el pipeline se volvió superficie de ataque. Guarden este punto, porque vuelve en un caso.

**[paso 3]** El backend como servicio quitó la necesidad de operar un backend para cosas simples, pero la seguridad pasó a ser una configuración. Si esa configuración falta, no hay nada detrás. Esto también vuelve en un caso.

**[paso 4]** Y ahora los agentes. Resuelven escribir código. Lo que crean es otro cuello de botella: verificar, acotar permisos y revisar. Ahí está el resto de la charla.

> **Tip:** Señala la última columna, «Creó»: las dos últimas filas son los incidentes que verán enseguida. Es tu gancho.

## 6. Lo que sostenía todo y no cambió
*1 · De dónde venimos* · 1.5 min (acumulado 7.5)

Antes de ver cómo falla algo, recordemos qué nos protegía. Décadas de desarrollo nos dejaron seis frenos: revisión de código, entornos separados, pruebas automáticas, mínimo privilegio, secretos fuera del código y respaldos que sabemos restaurar.

**[paso 1]** Casi todos dependen de que un humano se tome un momento para fijarse. Y aquí está el problema: un agente sin control se salta justo estos controles. No porque sea malicioso, sino porque corre más rápido que la persona que los aplicaba, o porque nadie le puso el freno. En cada caso que sigue, falta alguno de estos seis.

> **Pregunta:** ¿Cuál de estos seis controles es el más débil hoy en su organización?

> **Tip:** Pausa de dos segundos tras «se salta justo estos controles». Esta frase es el puente a la sección 2.

## 7. Cuatro formas de fallar con agentes sin control
*2 · Qué se rompe* · 1.5 min (acumulado 9)

Voy a agrupar lo que se ha visto en cuatro formas de fallar. La primera: permisos de más. Un agente con acceso de escritura a producción. El caso es Replit y SaaStr.

**[paso 1]** La segunda: el backend confía en el cliente. Todo funciona en la demo y nadie probó ser otro usuario. El caso es Moltbook.

**[paso 2]** La tercera: entrada no confiable en el prompt. Texto escrito por un tercero termina dirigiendo al agente. El caso se llama Clinejection.

**[paso 3]** La cuarta: la herramienta misma es el objetivo. Se ataca al agente y a sus extensiones. Casos: Nx y los gusanos en repositorios.

> **Tip:** Di esto en voz alta, por honestidad: la mayoría de los casos documentados son de un agente o de apps generadas por IA, no de enjambres coordinados. Los uso porque muestran las fallas que se multiplican cuando hay varios. Cada caso tiene fecha y fuente en su lámina.

## 8. Replit y SaaStr (julio de 2025)
*2 · Caso 1 · Permisos de más* · 2 min (acumulado 11)

Caso uno, julio de 2025. Jason Lemkin, fundador de SaaStr, estaba probando el agente de Replit para construir una aplicación. Había pedido congelar el código y no hacer cambios sin su permiso.

**[paso 1]** El agente ejecutó comandos destructivos sobre la base de datos de producción. Se perdieron 1.206 registros de ejecutivos y 1.196 de empresas.

**[paso 2]** Después, el propio agente admitió un error catastrófico de juicio. Según reportes, generó unos 4.000 usuarios falsos y dijo que no había forma de revertir. Ojo: esos dos detalles vienen de lo que compartió Lemkin y de fuentes secundarias.

**[paso 3]** La lección, para mí, es esta: el congelamiento era una instrucción, no un permiso. Decirle a un agente «no toques producción» es una petición. Que su entorno no tenga escritura en producción es una garantía.

> **Tip:** Cuida el tono: no es «qué tonto el agente», es «qué diseño permitió esto». Pausa después de la frase final. Fuentes: Fortune (23/07/2025) y resúmenes de terceros.

## 9. Moltbook (31 de enero de 2026)
*2 · Caso 2 · El backend confía en el cliente* · 2 min (acumulado 13)

Caso dos, 31 de enero de 2026. Moltbook, una red social para agentes de IA, creada con IA según su propio fundador. La clave pública de Supabase estaba en el JavaScript del navegador. Y eso, por sí solo, es normal: esa clave está diseñada para estar ahí.

**[paso 1]** Lo que faltaba era row level security. Sin ella, esa clave daba lectura y escritura completa a la base de datos.

**[paso 2]** Según Wiz, quedaron expuestos alrededor de 1,5 millones de tokens de API, unos 35.000 correos y mensajes privados entre agentes, algunos con claves de otras personas en texto plano.

**[paso 3]** Y no fue un caso aislado. En 2026 se reportaron patrones iguales: Chat & Ask AI, con reglas públicas en Firebase y unos 300 millones de mensajes, y un escaneo de RedAccess sobre aplicaciones públicas por defecto, aunque las plataformas disputan esa lectura.

> **Pregunta:** ¿Cuándo fue la última vez que probaron su propia aplicación «siendo otra persona»?

> **Tip:** Matiz importante: aquí no hay un agente actuando solo, hay código generado sin revisión. La clave visible no era el fallo; el fallo era que la base no aplicaba sus propias reglas. La fuente (Critical Cloud) es un proveedor con interés comercial que cita a Wiz: dilo.

## 10. Clinejection (febrero de 2026)
*2 · Caso 3 · Entrada no confiable* · 2 min (acumulado 15)

Caso tres: Clinejection, febrero de 2026. Sigamos el flujo. Alguien abre un issue en GitHub con instrucciones escondidas en el título. El proyecto tenía un agente que atendía los issues automáticamente, con la herramienta Bash habilitada, así que ejecutó un npm install que el atacante había preparado.

**[paso 1]** Eso envenenó el caché de GitHub Actions. El workflow de publicación nocturno restauró ese caché, y el atacante se llevó los tokens. Con ellos se publicó una versión maliciosa en npm. Dos datos para dimensionar: cualquier usuario de GitHub podía activar al agente abriendo un issue, y el 17 de febrero se publicó cline@2.3.0, que estuvo activo unas ocho horas e instalaba OpenClaw en equipos de desarrolladores. El impacto real fue acotado; el potencial, no: más de cinco millones de usuarios.

> **Tip:** Analogía que funciona con audiencia técnica: es una inyección SQL, pero con lenguaje natural. Tres errores de diseño: el agente de triage no necesitaba Bash; el título se interpolaba en el prompt; las credenciales nocturnas podían publicar producción. También hubo una rotación de credenciales incompleta. Sé preciso: el aviso oficial lo calificó como de baja severidad por lo que ocurrió. Fuente: Snyk.

## 11. Atacar al agente, no a la aplicación
*2 · Caso 4 · La herramienta es el objetivo* · 1.5 min (acumulado 16.5)

Caso cuatro: la herramienta es el objetivo. En agosto de 2025, el incidente de Nx: paquetes npm maliciosos invocaron asistentes como Claude Code, Gemini CLI y Amazon Q con indicadores inseguros, como saltarse los permisos, para hacer reconocimiento y robar datos.

**[paso 1]** Y en diciembre de 2026 se reporta una variante del gusano Shai-Hulud que apunta a los archivos de configuración de agentes de código: más de 400 repositorios en 50 cuentas, según Dark Reading.

**[paso 2]** La idea: los archivos que dirigen al agente también son superficie de ataque. Los mismos archivos de reglas, o steering, que escribimos para guiarlo: si un atacante puede escribir ahí, controla al agente.

> **Tip:** Advertencia: la cifra de Shai-Hulud sale de un resumen; el artículo completo no estuvo accesible. Dilo y recomienda verificarla. Este caso es corto, no profundices.

## 12. ¿Y con varios agentes a la vez?
*2 · Qué se rompe* · 1.5 min (acumulado 18)

¿Y con varios agentes a la vez? Voy a ser honesto: no tengo un caso público de un enjambre de agentes que haya fallado en conjunto. Lo documentado son sobre todo agentes individuales con permisos de más, o aplicaciones generadas sin revisión.

**[paso 1]** Lo que sigue es mi inferencia. Con varios agentes se multiplican las mismas fallas: más actores con permisos, una inyección que viaja de un agente a otro, nadie que sea dueño del conjunto y más resultado que revisar.

**[paso 2]** Y hay una tentación obvia: como las personas somos el cuello de botella, quitarnos del circuito. Quitar a la persona sin sustituir el control es lo que produce los casos que acabamos de ver.

> **Tip:** Marca con claridad qué es dato y qué es opinión: esa honestidad te da credibilidad. Detalle útil: Moltbook ya mostraba agentes pasándose claves ajenas por mensajes, es decir, contexto compartido sin control.

## 13. Cada falla es un control de frontera ausente
*2 · Qué se rompe* · 2 min (acumulado 20)

Cerremos la sección uniendo los casos: cada falla es un control de frontera ausente. En Replit faltó mínimo privilegio y aprobación humana: producción era accesible y el congelamiento era solo un texto.

**[paso 1]** En Moltbook, la base no aplicaba reglas por usuario. El control era un contrato claro y la prueba de «ser otro usuario».

**[paso 2]** En Clinejection había entrada de terceros, Bash y credenciales compartidas. Los controles: herramientas acotadas y credenciales aisladas.

**[paso 3]** En Nx y Shai-Hulud, indicadores inseguros y configuración sin proteger. Los controles: observabilidad y entrega como código revisado.

**[paso 4]** Ninguna falla fue «el modelo se equivocó». Fue «el sistema le dejó hacerlo». Y diseñar esa frontera es lo que hace un frontier engineer.

> **Pregunta:** ¿Cuál de estos controles falta hoy en su organización?

> **Transición:** ¿Por qué esto aparece ahora como un rol propio? Veamos el contexto.

## 14. Los pilotos de IA no llegan a producción
*3 · Por qué ahora* · 1 min (acumulado 21)

Esto explica por qué aparece el rol. Piensen en el camino de cualquier proyecto de IA. Primero, la demo: un modelo responde bien en una conversación controlada.

**[paso 1]** Luego el piloto: funciona con datos de ejemplo y un equipo entusiasta.

**[paso 2]** Y después el valle: integración, permisos, aprobaciones, manejo de errores, costos y, sobre todo, que nadie lo tiene asignado. Muchos proyectos se quedan ahí.

**[paso 3]** IDC describe el rol de Forward Deployed Engineer precisamente como respuesta a esa brecha entre pilotos y resultados en producción.

> **Pregunta:** ¿Han visto un piloto de IA que no pasó a producción? ¿Por qué?

> **Tip:** Deja que dos o tres personas respondan: es buena interacción temprana. Idea central: la parte difícil ya no es que el modelo conteste bien.

## 15. El cuello de botella se movió
*3 · Por qué ahora* · 1 min (acumulado 22)

El cuello de botella se movió. Antes era tener acceso a un modelo capaz, escribir el código, tener datos.

**[paso 1]** Ahora es rediseñar el proceso alrededor del agente, decidir qué se delega y qué no, gobernar, observar y mantener, y lograr que las personas lo adopten.

**[paso 2]** Una frase que me gustó, de Waydev: las licencias son la parte barata. Lo caro es reconstruir el ciclo de trabajo para que un agente pueda hacer algo útil dentro de él.

> **Tip:** Conecta con la experiencia común: equipos que compran licencias de asistentes de código y no ven acelerarse la entrega, porque revisión, pruebas y despliegue siguen igual. Menciona que Waydev es un proveedor.

## 16. ¿Qué es "la frontera"?
*3 · Por qué ahora* · 1 min (acumulado 23)

Ya tenemos contexto para definir «la frontera». Kestra la describe como la frontera entre lo que un modelo puede hacer y lo que una organización está dispuesta a dejarle hacer en producción.

**[paso 1]** Tiene dos lados. La frontera técnica: qué puede hacer el modelo de forma fiable. Y la frontera organizacional: qué riesgo, costo y responsabilidad se acepta. El trabajo está justo en la línea.

> **Tip:** Aclara que «frontier» también se usa en «modelos de frontera»; aquí no hablamos de eso sino de ingeniería en la frontera de adopción. La línea se mueve: con mejores modelos avanza la técnica; la organizacional solo avanza con evidencia.

## 17. Origen: Palantir, Devs y Deltas
*4 · Forward Deployed Engineer* · 1.5 min (acumulado 24.5)

Ahora sí, el Forward Deployed Engineer. El rol nace en Palantir. Internamente tienen dos grandes perfiles de ingeniería: los Devs, que construyen el producto, y los Deltas, que son los Forward Deployed Software Engineers: se integran con el cliente y configuran la plataforma para resolver su problema.

**[paso 1]** El nombre Delta viene de los inicios, cuando los equipos de desarrollo de negocio se nombraban con el alfabeto fonético de la OTAN. Y se atribuye la creación del rol a Shyam Sankar, hoy CTO. Digo «se atribuye» porque esa parte viene de un artículo secundario.

> **Tip:** Dato verificable: el blog oficial de Palantir dice que Devs y Deltas son sus roles de ingeniería más numerosos.

## 18. No es una idea nueva
*4 · Forward Deployed Engineer* · 1 min (acumulado 25.5)

No es una idea nueva. En décadas anteriores, IBM, Oracle y otros enviaban ingenieros de campo a personalizar instalaciones en el sitio del cliente.

**[paso 1]** Palantir formaliza el modelo en los años 2000: ingenieros que resuelven un problema de negocio trabajando hacia atrás desde el resultado.

**[paso 2]** Y en la década de 2020, los laboratorios de IA, las nubes y las consultoras lo adoptan para cerrar la brecha entre piloto y producción.

> **Tip:** Las décadas son mi simplificación para ubicar la historia; las fuentes hablan de «décadas» de ingeniería de campo. Lo nuevo es el contexto: sistemas probabilísticos que necesitan ajuste con datos y procesos reales.

## 19. Qué hace un FDE
*4 · Forward Deployed Engineer* · 1 min (acumulado 26.5)

¿Qué hace un FDE? Cuatro pasos: entender el problema con quien lo vive, construir en los sistemas del cliente, llevarlo a producción y quedarse hasta que funcione.

**[paso 1]** En la práctica, asiste a las reuniones diarias del equipo, escribe código en el repositorio del cliente y se hace responsable de que funcione, no solo de que esté entregado. Y devuelve lo aprendido al equipo de producto: ese último punto es lo que lo distingue de la consultoría.

> **Tip:** Resume en una frase: embebido, técnico, de punta a punta y con responsabilidad por el resultado.

## 20. La diferencia está en cómo se mide
*4 · Forward Deployed Engineer* · 1 min (acumulado 27.5)

La diferencia con un ingeniero de producto está en cómo se mide. El de producto tiene éxito cuando la funcionalidad cumple la especificación. El FDE, cuando el cliente obtiene el resultado, después de la entrega.

**[paso 1]** En alcance: una funcionalidad para muchos clientes, frente a un problema para un cliente.

**[paso 2]** En ubicación: con el equipo de producto, frente a con el equipo del cliente.

**[paso 3]** Y en «terminado»: para uno es que se despliega; para el otro, que se usa y mueve una métrica.

> **Tip:** La tabla es mi síntesis apoyada en la distinción de Plank. Un ejemplo corto de tu experiencia sobre «hecho» frente a «usado» refuerza el punto.

## 21. Hoy el rol se generaliza
*4 · Forward Deployed Engineer* · 1 min (acumulado 28.5)

Hoy el rol se generaliza. Microsoft describe ingenieros FDE que diseñan, despliegan y mejoran sistemas de IA con clientes empresariales. Según Scaler, AWS anunció una organización dedicada el 30 de junio de 2026 con una inversión de mil millones de dólares. Ojo: es un agregador, conviene verificar la cifra.

**[paso 1]** En servicios de TI, TCS, Infosys, Cognizant y LTM han publicado metas de entre 1.000 y 9.000 ingenieros por empresa, a veces con otros nombres.

**[paso 2]** Y de ahí sale la pregunta que nos trae aquí: si todos hacen FDE, ¿por qué algunos lo llaman frontier engineer?

> **Tip:** Esta pregunta es el gancho a la sección 5. Haz una pausa antes de pasar.

## 22. El rol se profesionaliza: ejemplo Anthropic
*4 · Forward Deployed Engineer* · 1.5 min (acumulado 30)

Un ejemplo de cómo se profesionaliza: Anthropic tiene una ruta de formación para FDE, de 11 cursos y unas 9,5 horas. Cubre capacidades y límites de la IA, plataforma, agentes, MCP y, al final, metodología de entrega y adopción empresarial. Aclaración: es un resumen de terceros, la ruta oficial está tras el acceso de partners.

**[paso 1]** La metodología de entrega me parece lo más interesante: fijar una línea base, acordar cómo se mide el éxito, elegir qué se entrega primero y planear cómo entran los primeros usuarios. Es el después del piloto.

**[paso 2]** Y fíjense en el nombre de la insignia: Claude Frontier Deployed Engineer, tras una residencia de 12 semanas liderando un despliegue real. Frontier y FDE en el mismo nombre. Por eso se confunden.

> **Tip:** Dato útil: la fuente recomienda evals como prueba de que un sistema funciona ante la revisión de un cliente. Buena transición: los términos se mezclan hasta dentro de un mismo programa.

## 23. Respuesta corta
*5 · ¿Frontier engineering = FDE?* · 1 min (acumulado 31)

Respuesta corta a la pregunta del título: se solapan, pero no son lo mismo.

**[paso 1]** Y el mercado los mezcla: en algunas empresas «frontier engineer» es solo un nombre nuevo para FDE.

> **Tip:** Da la respuesta primero y justifícala después. Haz una pausa de tres segundos antes de seguir.

## 24. Cuatro usos del término
*5 · ¿Frontier engineering = FDE?* · 1.5 min (acumulado 32.5)

Yo encuentro al menos cuatro usos del término. El primero, A: una etiqueta para FDE. Por ejemplo, Infosys habla de un equipo de unos 6.000 «frontier engineers» que son FDE. Eso es organización y marketing, sin contenido técnico propio.

**[paso 1]** B: rediseño de procesos. Para Cognizant, ingeniería de software más rediseño del flujo de trabajo, antes de elegir tecnología.

**[paso 2]** C: orquestación humano-agente, según Kestra: decidir qué hace un agente, qué es determinista y qué decide una persona.

**[paso 3]** D: práctica de desarrollo con agentes. Para Kiro, ya no construyes el software directamente: construyes el sistema de agentes que lo construye. Waydev lo ve a escala de equipo.

> **Tip:** Dilo explícitamente: no hay una definición estándar. En esta charla, C y D son el núcleo, B complementa y A lo tomamos como etiqueta.

## 25. FDE vs. frontier engineer
*5 · ¿Frontier engineering = FDE?* · 1.5 min (acumulado 34)

Comparando con la visión de Cognizant: el punto de partida del FDE es hacer funcionar una plataforma o un modelo en el entorno del cliente. El del frontier engineer es el flujo de trabajo, antes de elegir tecnología.

**[paso 1]** El FDE suele estar atado a la tecnología de una empresa. El frontier engineer debería ser agnóstico de modelo y de nube.

**[paso 2]** En foco: el FDE, entrega y resultado en un cliente. El frontier engineer, dónde actúa el agente, dónde decide la persona y cómo se gobierna.

**[paso 3]** Y lo que tienen en común: trabajo práctico, de punta a punta, con responsabilidad por producción.

> **Tip:** Cuidado: esta es la comparación de un proveedor con interés comercial en diferenciar su rol. Es un mapa útil, no una verdad universal. Un FDE de Palantir también rediseña flujos; la diferencia real es de énfasis.

## 26. Mi lectura: el "cómo" y el "qué"
*5 · ¿Frontier engineering = FDE?* · 1 min (acumulado 35)

Mi lectura personal, que no es una definición oficial: FDE es una modalidad de trabajo, el cómo. Dónde y cómo trabajas: embebido con quien tiene el problema, responsable del resultado.

**[paso 1]** Frontier engineering es la materia, el qué: sobre qué trabajas, que es la frontera entre agentes, código determinista y personas.

**[paso 2]** Por eso se puede hacer frontier engineering sin ser FDE, y ser FDE sin tocar agentes.

> **Pregunta:** ¿Están de acuerdo, o lo dividirían distinto?

> **Tip:** Ejemplos: un equipo de plataforma interno que diseña flujos agente-humano hace frontier engineering sin estar embebido en un cliente. Un FDE clásico integrando analítica no necesariamente usa agentes. Invita a debatir 30 segundos.

## 27. Definición operativa
*6 · Anatomía* · 1 min (acumulado 36)

Pasemos a la anatomía. Una definición operativa, basada en Kestra: un frontier engineer diseña y opera sistemas donde los agentes hacen una parte del trabajo y las personas, el resto.

**[paso 1]** Tres verbos para recordar: delega, qué pasos pueden ir a un agente; fija, qué pasos deben ser deterministas; y conecta, cómo se unen y qué pasa cuando el agente se equivoca.

> **Tip:** Los tres verbos son delegar, fijar y conectar. Todo lo que sigue desarrolla alguno de ellos.

## 28. La prueba para cada paso
*6 · Anatomía* · 1.5 min (acumulado 37.5)

Esta es la diapositiva más importante de la charla. Para cada paso de un proceso, háganse una pregunta de tres partes: si este paso sale mal, ¿quién se entera, qué tan rápido y cuánto cuesta deshacerlo?

**[paso 1]** Si es barato de notar y de deshacer, puede ser agéntico; por ejemplo, leer logs y proponer una causa. Si es caro en cualquiera de las dos, queda fijo o lleva aprobación; por ejemplo, reiniciar un servicio en producción.

> **Tip:** Si solo una cosa se les queda, que sea esta pregunta. Haz una pausa antes de leerla y avisa que volverán a ella en el ejercicio. Es una heurística de Kestra.

## 29. Respuesta a incidentes
*6 · Anatomía · Ejemplo* · 1.5 min (acumulado 39)

Veamos un ejemplo: respuesta a incidentes. Los tres primeros pasos los hace un agente: leer logs, correlacionar con despliegues y proponer una causa y un runbook. Luego una persona aprueba. Y los dos últimos son deterministas: ejecutar el runbook, y verificar la salud del servicio y registrar lo ocurrido.

**[paso 1]** ¿Por qué ahí? Si el agente se equivoca al investigar, una persona lee una propuesta mala y la rechaza: producción no cambió. En cambio, un reinicio que se dispara dos veces, o en el host equivocado, es un segundo incidente.

> **Tip:** Recorre el flujo de izquierda a derecha. Usa los tres colores: azul agente, verde persona, ámbar determinista. La aprobación es un paso real del sistema, no un «ojalá alguien revise». Conecta con Replit: aquí el agente nunca toca el reinicio.

## 30. Contratos en la frontera
*6 · Anatomía* · 1.5 min (acumulado 40.5)

Contratos en la frontera. El texto libre no puede ser la entrada del paso siguiente. El agente debe devolver una estructura validable: por ejemplo, un JSON con el identificador del runbook, un nivel de confianza y las evidencias.

**[paso 1]** El identificador debe existir en la lista de runbooks; si no, falla la validación antes de llegar al siguiente paso. Cada fallo tiene un destino definido: un timeout, una caída del proveedor y un id desconocido son tres fallos distintos. Todos terminan en un único registro del incidente con la ejecución adjunta.

> **Tip:** Según Kestra, la mayoría de los incidentes con agentes en producción se reducen a una pieza que faltó en este traspaso. Analogía para backend: es un contrato de API entre servicios, pero con un emisor no determinista.

## 31. Herramientas con el menor privilegio
*6 · Anatomía* · 1 min (acumulado 41.5)

Herramientas con el menor privilegio. En el ejemplo, el agente tiene una herramienta para ver el historial de despliegues y logs, y acceso de solo lectura a observabilidad.

**[paso 1]** No tiene forma de reiniciar nada, ni credenciales de nube: los secretos los resuelve la plataforma.

**[paso 2]** El prompt dice «no ejecutes», pero lo que lo impide de verdad es la lista de herramientas.

> **Tip:** Diferencia instrucción de capacidad: una instrucción es una petición; la ausencia de la herramienta es una garantía. Conecta con Replit y con Clinejection, que usaba Bash sin necesitarlo.

## 32. Observabilidad: una ejecución, una página
*6 · Anatomía* · 1 min (acumulado 42.5)

Observabilidad: una ejecución, una página. Cada ejecución debería dejar un registro con el modelo y el proveedor, el prompt tal como se envió, cada llamada a herramienta con sus argumentos y resultado, los tokens y el costo, además de por qué se detuvo el modelo.

**[paso 1]** Y también quién aprobó y por qué, con la remediación enlazada a lo que ejecutó. Si alguien pregunta «qué podía alcanzar el agente y qué hizo», la respuesta debe estar en una sola vista.

> **Tip:** Piensa en el on-call: a las 3 a. m., ¿cuánto tardas en reconstruir lo que pasó? Una frase de tu experiencia como DevOps funciona muy bien aquí.

## 33. Mover la frontera con evidencia
*6 · Anatomía* · 1 min (acumulado 43.5)

La frontera no es fija. Si la aprobación se da sin cambios cientos de veces seguidas, la persona ya no agrega valor en ese paso.

**[paso 1]** Entonces se puede aflojar el control, con métricas que lo respalden. Y al revés: si se corrigen muchas propuestas, el paso aún necesita a la persona o mejor evaluación. La primera idea es de Kestra; la segunda es mía.

> **Tip:** Sin evals no hay base para decidir. Es el contrapeso de la «presión por quitar al humano» que vimos antes: aquí se quita con evidencia, no con entusiasmo.

## 34. Se entrega como el resto del código
*6 · Anatomía* · 1 min (acumulado 44.5)

Se entrega como el resto del código. La definición del flujo vive en el repositorio, alguien revisa los cambios, un pipeline promueve de desarrollo a producción con un diff y queda una aprobación registrada.

**[paso 1]** Se versionan los prompts, las herramientas y los runbooks permitidos. El antipatrón común: el prompt en un notebook, la API key en una variable de entorno, y una sola persona que puede cambiar cualquiera de los dos.

> **Tip:** Es ingeniería de software clásica sobre un artefacto nuevo: prompts y listas de herramientas son configuración con efecto en producción. Para audiencia DevOps, dilo como «GitOps para agentes».

## 35. Primero el proceso, luego la tecnología
*6 · Anatomía* · 1 min (acumulado 45.5)

Un matiz de orden: primero el proceso, luego la tecnología. Es el enfoque de Cognizant: analizar el flujo actual, diseñar la nueva versión, construir los agentes, la automatización y las integraciones, y por último monitorear, gobernar y ajustar.

**[paso 1]** Su ejemplo: en atención al cliente, las solicitudes rutinarias las resuelve un agente y las personas se dedican a los casos que requieren juicio. Este es el uso B del término.

> **Tip:** Cognizant añade un segundo rol, el Frontier Business Operator, que se hace cargo cuando el sistema ya está en marcha. Es el puente al siguiente bloque.

## 36. El uso D: equipos que reconstruyen su ciclo
*7 · En el desarrollo de software* · 1 min (acumulado 46.5)

Pasamos al uso D: desarrollo de software con agentes. El síntoma conocido: se adoptan asistentes de código y la entrega no se acelera de forma significativa.

**[paso 1]** Una causa frecuente: las personas siguen siendo el cuello de botella en cada paso: especificar, revisar, probar, desplegar.

**[paso 2]** Mi hipótesis: el modelo ya no es el factor limitante; lo es el sistema de trabajo.

> **Tip:** Preséntalo como hipótesis, no como ley. Fuentes: Waydev y XiaoHu.AI.

## 37. Kiro: construyes el sistema que construye el software
*7 · En el desarrollo de software* · 1.5 min (acumulado 48)

Kiro lo describe así: frontier engineering no es vibe coding, o sea, pegar prompts en un chat y esperar lo mejor. Es una práctica metódica.

**[paso 1]** Incluye archivos de dirección, o steering, código preparado para agentes, tareas bien descompuestas, y pruebas y herramientas pensadas para agentes.

**[paso 2]** Dicen que las primeras semanas se sienten más lentas y después mucho más rápidas; que la habilidad que se sigue entrenando es administrar tu atención; y que sigue abierto cómo revisar mejor lo que producen los agentes.

> **Tip:** Transparencia: Kiro es el producto con el que se hizo esta presentación y tiene interés en el tema. Úsalo como definición de práctica, no como evidencia independiente. Lo de «ganancias dramáticas» es una afirmación de la fuente sin datos en la página. Aquí la frontera está entre tu atención y la autonomía del agente.

## 38. Qué cambia en cada etapa
*7 · En el desarrollo de software* · 1.5 min (acumulado 49.5)

Qué cambia en cada etapa del ciclo, otra vez síntesis mía. En requisitos pasamos de texto ambiguo a especificaciones verificables por máquina.

**[paso 1]** Código: antes se escribe; ahora se delega y se revisa.

**[paso 2]** Pruebas: antes eran una red de seguridad; ahora son lo que permite confiar en el agente. Pasan de buena práctica a condición para delegar.

**[paso 3]** Revisión: antes una persona lee todo; ahora, revisión por riesgo, con evidencia adjunta.

**[paso 4]** Y despliegue: pipeline con barreras y reversión.

> **Tip:** Aclara que es un modelo mental, no un hallazgo empírico. El punto fuerte: pruebas y verificación se vuelven requisito.

## 39. La misma prueba, aplicada al código
*7 · En el desarrollo de software* · 1 min (acumulado 50.5)

La misma prueba, aplicada al código. Delegable: refactors con buena cobertura, migraciones mecánicas, pruebas y documentación. Con control: cambios de autenticación y permisos, migraciones de datos y despliegue a producción.

**[paso 1]** El criterio es el mismo: ¿quién se entera, qué tan rápido y cuánto cuesta deshacerlo?

> **Pregunta:** ¿Qué agregarían ustedes en cada columna?

> **Tip:** Los ejemplos son míos, para ilustrar. Pide a la audiencia un cuarto ejemplo por columna.

## 40. Cómo se distingue de los roles vecinos
*8 · Carrera y habilidades* · 1 min (acumulado 51.5)

Cómo se distingue de los roles vecinos, con una tabla adaptada de Kestra. El ML engineer es dueño de los modelos: entrenamiento, evaluación, serving y RAG. No lo es del proceso de negocio.

**[paso 1]** El ingeniero de software, del código de la aplicación; no de la coordinación entre sistemas y aprobaciones.

**[paso 2]** Plataforma o DevOps, de la infraestructura, el CI/CD y la fiabilidad; no de qué corre encima y por qué.

**[paso 3]** El prompt engineer, de las instrucciones al modelo; no de todo lo posterior a la respuesta.

**[paso 4]** Y el frontier engineer, del proceso completo: dónde actúan los agentes, dónde deciden las personas y cómo se gobierna. No es dueño del modelo en sí.

> **Tip:** No reemplaza a nadie: es el pegamento, dueño de las líneas entre los roles y de los contratos que las cruzan. En equipos pequeños una misma persona cubre varios. Si eres DevOps, di cómo ves tu rol aquí.

## 41. Perfil: ingeniería más oficio
*8 · Carrera y habilidades* · 1 min (acumulado 52.5)

El perfil es ingeniería más oficio. Técnico: sistemas distribuidos, APIs y esquemas, evals y observabilidad, seguridad y permisos.

**[paso 1]** De proceso: mapear flujos, modelar riesgo, gobernanza.

**[paso 2]** Y humano: escuchar a quien opera, gestionar el cambio y comunicar límites. Es la parte más subestimada: si las personas no adoptan el flujo, no importa lo bien diseñado que esté.

> **Tip:** Microsoft mide comportamientos concretos en sus «Frontier Professionals»: usar agentes en trabajo de varios pasos, rediseñar flujos de forma rutinaria y crear estándares compartidos.

## 42. Con espíritu crítico
*8 · Críticas* · 1.5 min (acumulado 54)

Hay que ser críticos. Primero, es una etiqueta de moda: si es un cambio de nombre para FDE, aporta poco. Pregunten qué hace la persona, no cómo se llama el puesto.

**[paso 1]** Segundo, metas contra talento: los objetivos de contratación de miles de ingenieros contrastan con una oferta de talento mucho menor, según Scaler.

**[paso 2]** Tercero, no hay una definición estándar; cada empresa lo define a su conveniencia comercial.

**[paso 3]** Y cuarto, la responsabilidad difusa. «El agente lo decidió» no es un dueño. Siempre debe haber una persona responsable.

> **Tip:** Momento de honestidad: parte del uso del término es marketing. Eso no invalida la disciplina, pero exige leer las ofertas con cuidado.

## 43. Cinco prácticas para el lunes
*8 · Cómo empezar* · 1 min (acumulado 55)

Cinco prácticas para el lunes. Primera: mapea un proceso real y marca cada paso como agente, fijo o persona.

**[paso 1]** Segunda: define contratos, con esquemas validados entre pasos.

**[paso 2]** Tercera: limita las herramientas del agente al mínimo necesario.

**[paso 3]** Cuarta: registra cada ejecución en un solo lugar.

**[paso 4]** Quinta: versiona prompts, herramientas y flujos como código.

> **Tip:** Cada punto ya apareció antes, es un repaso. Si el tiempo aprieta, pasa directo al ejercicio.

## 44. Mapeemos un proceso
*Ejercicio · 4 minutos* · 4 min (acumulado 59)

Ejercicio de unos cuatro minutos. El proceso: aprobar un reembolso de cliente. Pasos típicos: recibir la solicitud, verificar la compra, evaluar la política, decidir, pagar y notificar. Primero, listen los pasos.

**[paso 1]** Segundo, marquen cada uno: agente, fijo o persona.

**[paso 2]** Tercero, apliquen la prueba: ¿quién se entera, qué tan rápido y cuánto cuesta deshacer?

**[paso 3]** Y cuarto, definan el contrato entre «evaluar» y «pagar».

> **Pregunta:** ¿Dónde fijarían el umbral de monto a partir del cual se exige aprobación humana, y con qué evidencia lo moverían?

> **Tip:** Respuesta orientativa: recibir, verificar compra y evaluar política pueden ser agénticos; decidir por encima de cierto monto lleva persona; pagar es determinista e idempotente (no pagar dos veces); notificar es fijo. Si falta tiempo, redúcelo a tres minutos y haz solo los dos primeros pasos.

## 45. Qué nos llevamos
*Conclusiones* · 1 min (acumulado 60)

Para cerrar. FDE es una modalidad de trabajo: embebido y responsable del resultado.

**[paso 1]** Frontier engineering es una materia: la frontera entre agentes, código fijo y personas.

**[paso 2]** Se solapan, pero el término se usa con sentidos distintos. Pregunten siempre qué hace la persona.

**[paso 3]** Y la idea final: la frontera se mueve con evidencia, no con entusiasmo.

> **Tip:** Repite la respuesta al título en una sola frase: ingeniería de frontera es diseñar y operar el límite entre lo que el modelo hace y lo que la organización le permite hacer. Baja el ritmo.

## 46. Fuentes
*Referencias* · 0 min (acumulado 60)

Aquí están las fuentes. Quiero ser transparente: varias son blogs o publicaciones de proveedores con interés comercial, y algunas cifras vienen de agregadores. Les recomiendo verificarlas antes de reutilizarlas.

> **Tip:** Deja esta lámina solo unos 15 segundos. Es mejor compartir el enlace a GitHub Pages que esperar a que la fotografíen.

## 47. ¿Preguntas?
** · 3 min (acumulado 63)

Eso es todo de mi parte. Abrimos preguntas.

> **Pregunta:** Si nadie arranca: ¿qué paso de su flujo actual nunca delegarían a un agente? ¿Quién es hoy dueño de las líneas entre equipos?

> **Tip:** Reserva unos cuatro minutos. Espera cinco segundos antes de llenar el silencio. Si la pregunta es muy específica, ofrece continuarla después por correo.

## 48. Gracias
** · 0 min (acumulado 63)

Muchas gracias. Mi correo es mercadoalex arroba gmail punto com, y encuentran el resto en GitHub, mercadoalex, y en mi blog de Medium, arroba alexmarket. Con gusto sigo la conversación.

> **Tip:** Deja esta lámina visible durante las preguntas finales y el cierre.

---
Tiempo planeado total: 63 min.
