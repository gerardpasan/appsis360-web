"""Contenido editorial de appsis360.com: páginas por temática y artículos del blog.

Para añadir un artículo, copia uno de BLOG, cambia slug, fecha y textos, y ejecuta `python3 build.py`.
- slug: dirección (appsis360.com/blog/<slug>/), en minúsculas y con guiones.
- fecha: AAAA-MM-DD. Los artículos con fecha futura no se publican hasta ese día (al volver a generar la web).
- tema: su temática del blog (una clave de CATS: "futbol-base", "celebraciones", ...).
- apps: apps relacionadas (slugs de apps.json); la primera sale destacada.
- cuerpo: HTML sencillo (h2, p, ul, ol, b). Sin scripts.
"""

# Temáticas del blog: clave, nombre y, si la tiene, su página temática en la web.
# Una temática sin artículos no se muestra.
CATS = [
    ("futbol-base", "Fútbol base", "futbol-base"),
    ("celebraciones", "Celebraciones", "regalos-y-eventos"),
    ("hogar", "Hogar", None),
    ("movilidad", "Movilidad", None),
    ("productividad", "Productividad", None),
    ("series-y-pelis", "Series y pelis", "series-y-peliculas"),
]

TEMAS = {
    "futbol-base": {
        "cat": "futbol-base",
        "ico": "⚽",
        "banner": ("¿Entrenas, coordinas un club u organizas torneos de fútbol base?", "Tres apps gratuitas pensadas para ti.", "Ver apps para fútbol base"),
        "papeles": "Una app para cada papel del club",
        "titulo": "Apps para fútbol base",
        "seo": "Apps para fútbol base: estadísticas, entrenamientos y torneos | Appsis360",
        "desc": "Apps gratuitas para entrenadores, coordinadores y organizadores de fútbol base: estadísticas de partido desde la banda, planificador de campos del club y torneos con resultados en directo.",
        "h1": "Apps para <em>fútbol base</em>, hechas desde la banda.",
        "intro": "Tres apps gratuitas para el día a día de un club: llevar las estadísticas del partido desde el móvil, repartir los campos de entrenamiento de toda la temporada y organizar un torneo con resultados en directo para las familias. Se abren en el navegador, se instalan en el móvil y funcionan sin cobertura en el campo.",
        "color": "#0b5d3b",
        "apps": ["statbench360", "pitchplan360", "cupplan360"],
        "perfiles": [
            ("🧢", "Entrenadores", "Lleva el marcador, los goles, las tarjetas y los minutos de cada jugador sin papel. Planifica los cambios para que todos sumen minutos y repasa la temporada jugador a jugador.", "statbench360"),
            ("📋", "Coordinadores de club", "Define una vez el horario tipo de cada equipo y campo, ajústalo cada semana con partidos y festivos, y envíalo a los entrenadores en PDF o por WhatsApp.", "pitchplan360"),
            ("🏆", "Organizadores de torneos", "Crea categorías, grupos y calendario por campos. Los anotadores llevan el acta desde el móvil y las familias siguen resultados y clasificación con un enlace.", "cupplan360"),
        ],
        "faq": [
            ("¿Son gratis?", "Sí. Las tres apps son gratuitas, sin publicidad y sin registro para empezar."),
            ("¿Hay que descargarlas de una tienda?", "No. Se abren desde el navegador y se instalan en el móvil o el ordenador en un minuto, como cualquier app."),
            ("¿Funcionan sin cobertura en el campo?", "Sí. Después de abrirlas una vez con conexión, StatBench360 y PitchPlan360 funcionan sin cobertura, y en CupPlan360 los anotadores pueden seguir llevando el acta y se sincroniza al volver la conexión."),
            ("¿Sirven para fútbol 7, fútbol 8 y fútbol 11?", "StatBench360 está pensada para fútbol 11 y fútbol 8, y CupPlan360 para torneos de fútbol base con partidos cortos. PitchPlan360 sirve para cualquier club, tenga los campos que tenga."),
            ("¿Qué pasa con los datos de los niños?", "Por defecto, los datos se quedan en tu dispositivo. Cuando algo se comparte por internet, se guarda lo mínimo (nombre y dorsal en los torneos, por ejemplo) y el organizador puede ocultar los nombres. Lo explicamos al detalle en la política de privacidad."),
        ],
    },
    "regalos-y-eventos": {
        "cat": "celebraciones",
        "ico": "🎁",
        "banner": ("¿Siempre te toca organizar los regalos, la cena o el viaje del grupo?", "Amigo invisible, listas de deseos y cuentas claras, por WhatsApp.", "Ver apps para celebraciones"),
        "papeles": "Una app para cada cosa que organizas",
        "titulo": "Apps para regalos y eventos",
        "seo": "Amigo invisible online, lista de deseos y pagos de grupo | Appsis360",
        "desc": "Apps gratuitas para organizar celebraciones por WhatsApp: sorteo del amigo invisible, lista de deseos sin regalos repetidos y control de quién ha pagado la cena, el viaje o el regalo del grupo.",
        "h1": "Regalos y eventos, <em>sin perseguir a nadie</em>.",
        "intro": "Dos apps gratuitas para quien siempre acaba organizando: el amigo invisible, la lista de deseos para Reyes o un cumpleaños, y los pagos de la cena, el viaje o el regalo del grupo. Todo se envía por WhatsApp y quien lo recibe no instala nada ni crea cuenta.",
        "color": "#8a1426",
        "apps": ["secretgift360", "paylist360"],
        "perfiles": [
            ("🎄", "Amigo invisible", "Sortea el amigo invisible de la familia, los amigos o el trabajo sin que nadie vea el resultado, ni siquiera tú. También «Roba un regalo» y la votación del mejor regalo.", "secretgift360"),
            ("👑", "Lista de deseos", "Haz tu carta para Reyes, un cumpleaños o una boda con fotos, talla o tienda, y mándala al grupo: cada uno reserva en secreto lo que regala y nadie repite.", "secretgift360"),
            ("💶", "Pagos del grupo", "Cena de Navidad, viaje, excursión o regalo de grupo: pon quién paga qué y los plazos, y cada uno apunta su pago con el justificante desde su enlace.", "paylist360"),
        ],
        "faq": [
            ("¿Son gratis?", "Sí. SecretGift360 y PayList360 son gratuitas, sin publicidad y sin registro."),
            ("¿Los demás tienen que instalar algo?", "No. Quien organiza usa la app y el resto abre un enlace de WhatsApp en el navegador."),
            ("¿Quien organiza el amigo invisible ve el resultado?", "No. El sorteo se hace en el móvil y cada persona ve solo a quién le ha tocado."),
            ("En la lista de deseos, ¿ve la persona lo que le van a regalar?", "No. Las reservas se mantienen en secreto hasta que indica que ha abierto los regalos."),
            ("¿Se paga a través de PayList360?", "No. Cada uno paga por su cuenta, como siempre, y PayList360 lleva el control de quién ha pagado, quién falta y los justificantes."),
        ],
    },
    "series-y-peliculas": {
        "cat": "series-y-pelis",
        "ico": "🛋️",
        "banner": ("¿Media hora eligiendo qué ver y nadie se pone de acuerdo?", "Series, pelis y deporte en la tele, decididos entre todos.", "Ver apps para el sofá"),
        "papeles": "Para cada plan de sofá",
        "titulo": "Apps para series, pelis y tele",
        "seo": "Qué ver esta noche: apps para series, películas y tele | Appsis360",
        "desc": "Apps gratuitas para decidir qué ver: lista de series y películas compartida con la familia o los amigos, y qué deporte hay hoy en la tele. Sin cuentas y en español.",
        "h1": "Qué ver esta noche, <em>decidido entre todos</em>.",
        "intro": "Dos apps gratuitas para el sofá: una lista compartida de series y películas, con la nota de cada uno, un ranking de quién ve más y propuestas según vuestros gustos, y una guía del deporte que dan hoy, con la hora y el canal. Se abren en el navegador, en español y sin crear cuenta.",
        "color": "#8f1d46",
        "apps": ["sofaclub360", "sporttext360"],
        "perfiles": [
            ("🎄", "Familias en vacaciones", "En Navidad, en Semana Santa o un domingo de lluvia. Cada uno apunta lo que le apetece ver y, cuando toca sofá, la app propone un título de esa lista que nadie haya visto todavía. El ranking del sofá dice quién lleva más pelis y capítulos.", "sofaclub360"),
            ("💛", "Parejas", "Una lista para los dos, con lo pendiente y por qué capítulo va cada uno. Se acabó adelantarse sin querer.", "sofaclub360"),
            ("🍿", "Amigos y compañeros de piso", "Las recomendaciones dejan de perderse en el chat: quedan apuntadas con quién las hizo, cada uno pone su nota y el ranking dice quién va ganando.", "sofaclub360"),
            ("📺", "Quien quiere ver el partido", "Qué deporte hay hoy, a qué hora y en qué canal, con lo que se puede ver gratis marcado.", "sporttext360"),
        ],
        "faq": [
            ("¿Son gratis?", "Sí. SofaClub360 y SportText360 son gratuitas, sin anuncios y sin registro."),
            ("¿Se ven las series y las películas en la app?", "No. SofaClub360 sirve para apuntar, valorar y elegir. Te dice en qué plataformas de España está cada título, según JustWatch."),
            ("¿Los demás tienen que instalar algo?", "No. Mandas el enlace de la lista por WhatsApp, cada uno lo abre en su navegador, escribe su nombre y ya está dentro."),
            ("¿Sirve para elegir una película con niños?", "Sí, para apuntar entre todos y decidir. Cada título lleva su edad recomendada y puedes filtrar por ella. Es la oficial de España o, si falta, la de Alemania; si un título no la tiene, compruébala en la plataforma."),
            ("¿Quién puede ver nuestra lista?", "Solo quien tiene su enlace, que también puede cambiarla. Mándalo solo a tu gente; si se escapa, puedes cambiarlo y el antiguo deja de funcionar."),
        ],
    },
}

BLOG = [
    {
        "slug": "estadisticas-partido-futbol-base-desde-la-banda",
        "fecha": "2026-12-31",
        "tema": "futbol-base",
        "apps": ["statbench360"],
        "titulo": "Cómo llevar las estadísticas de un partido de fútbol base desde la banda",
        "desc": "Qué datos merece la pena apuntar en un partido de fútbol base, cómo hacerlo sin perderte el partido y cómo usarlos después para que todos los jugadores crezcan.",
        "emoji": "📊",
        "cuerpo": """
<p>En fútbol base, el entrenador hace de todo: corrige, anima, hace cambios y, encima, intenta acordarse de quién marcó y cuántos minutos jugó cada uno. Apuntarlo en una libreta acaba en tachones y en datos que nadie vuelve a mirar. Esta guía te ayuda a decidir qué apuntar y cómo hacerlo sin dejar de mirar el campo.</p>

<h2>Qué datos merece la pena apuntar</h2>
<p>No hace falta un informe de un equipo profesional. Con pocos datos bien recogidos tienes mucha información:</p>
<ul>
<li><b>Minutos jugados por jugador.</b> Es el dato más útil en fútbol base: te dice si el reparto de minutos es justo a lo largo de la temporada.</li>
<li><b>Goles y asistencias.</b> Sirven para reconocer el trabajo de quien da el pase, no solo de quien marca.</li>
<li><b>Tarjetas.</b> Para controlar sanciones y hablar de comportamiento con datos, no con impresiones.</li>
<li><b>Cambios.</b> Quién entra, quién sale y en qué minuto. Con esto se calculan solos los minutos.</li>
</ul>
<p>Si tienes ayudante, podéis añadir tiros, recuperaciones o paradas. Si estás solo, quédate con los cuatro de arriba.</p>

<h2>Cómo apuntar sin perderte el partido</h2>
<ol>
<li><b>Prepara la convocatoria antes de llegar al campo.</b> Titulares y suplentes listos para no improvisar en el calentamiento.</li>
<li><b>Apunta los hechos, no los minutos.</b> Si registras la hora de cada cambio, los minutos de cada jugador salen solos al final.</li>
<li><b>Un toque por acción.</b> Gol, tarjeta o cambio tienen que poder apuntarse en un segundo. Si cuesta más, acabarás dejándolo.</li>
<li><b>Corrige al terminar.</b> Es normal equivocarse en un gol o en un dorsal. Lo importante es que puedas arreglarlo después sin rehacerlo todo.</li>
</ol>

<h2>Usa los datos para que todos jueguen</h2>
<p>El valor de las estadísticas en fútbol base no está en saber quién es el máximo goleador, sino en ver la temporada completa: quién lleva menos minutos, quién ha jugado poco en su posición o quién ha mejorado. Con esos datos, las conversaciones con jugadores y familias son más fáciles y más justas.</p>
<p>Un buen hábito es planificar los cambios antes del partido para repartir los minutos, y revisar cada mes el total de minutos por jugador.</p>

<h2>Una app para hacerlo desde el móvil</h2>
<p><b>StatBench360</b> está pensada justo para esto: cronómetro, marcador, goles, asistencias, tarjetas y cambios con un toque desde la banda, y los minutos de cada jugador se calculan solos. Tiene un planificador de cambios que te avisa cuando toca hacer uno, genera el acta del partido en PDF y guarda las estadísticas de toda la temporada. Funciona sin cobertura y es gratis.</p>
""",
    },
    {
        "slug": "como-organizar-torneo-futbol-base-un-dia",
        "fecha": "2026-12-31",
        "tema": "futbol-base",
        "apps": ["cupplan360"],
        "titulo": "Cómo organizar un torneo de fútbol base de un día: guía paso a paso",
        "desc": "Desde el formato y el calendario hasta las actas y los resultados para las familias: todo lo que necesitas para que tu torneo de fútbol base salga redondo.",
        "emoji": "🏆",
        "cuerpo": """
<p>Un torneo de fútbol base de un día es una fiesta para los jugadores y un pequeño reto para quien lo organiza: muchos partidos cortos, varios campos a la vez, familias preguntando resultados y horarios que se retrasan. Con una buena preparación, el día del torneo solo hay que disfrutarlo.</p>

<h2>1. Decide el formato</h2>
<ul>
<li><b>Número de equipos y categorías.</b> Cuenta cuántos campos tienes y cuántas horas: eso marca cuántos partidos caben.</li>
<li><b>Grupos y fases.</b> Lo más habitual es una fase de grupos en la que todos juegan varios partidos y, después, cruces o una clasificación final.</li>
<li><b>Duración de los partidos.</b> En categorías pequeñas suelen ser partidos cortos. Deja siempre unos minutos entre partido y partido para cambiar de equipos.</li>
<li><b>Normas de desempate.</b> Decide antes cómo se desempata (enfrentamiento directo, diferencia de goles, goles a favor) y avísalo a los equipos.</li>
</ul>

<h2>2. Prepara el calendario por campos</h2>
<p>El calendario es la pieza clave. Reparte los partidos para que ningún equipo juegue dos seguidos y para que cada campo tenga siempre un partido en marcha. Publica los horarios con antelación y ten claro qué pasa si un partido se retrasa.</p>

<h2>3. Invita a los equipos y pide las plantillas</h2>
<p>Pide a cada equipo su lista de jugadores con dorsal antes del torneo. Así el día del torneo no se pierde tiempo apuntando nombres. Recoge solo lo necesario: nombre y dorsal bastan.</p>

<h2>4. Organiza a los anotadores</h2>
<p>Cada partido necesita alguien que lleve el acta: resultado, goles y tarjetas. Si cada anotador lo apunta desde el móvil, la clasificación se actualiza sola y te ahorras pasar papeles a limpio al final del día.</p>

<h2>5. Resultados en directo para las familias</h2>
<p>La pregunta que más se repite en un torneo es «¿cómo vamos?». Un enlace con los resultados y la clasificación en directo evita colas en la mesa de organización. Piensa en la privacidad: en categorías pequeñas, mostrar solo el dorsal puede ser suficiente.</p>

<h2>6. Lista de comprobación del día</h2>
<ul>
<li>Balones, petos y botiquín por campo.</li>
<li>Horarios impresos en la entrada por si alguien no tiene móvil.</li>
<li>Una persona libre para resolver imprevistos.</li>
<li>Medallas o trofeos contados por categoría.</li>
</ul>

<h2>Una app para organizarlo</h2>
<p><b>CupPlan360</b> está pensada para organizadores de torneos de fútbol base. Un asistente paso a paso te guía para crear categorías, equipos y grupos; la app reparte los partidos por campos y horarios sin que coincidan, e invitas a cada equipo, anotador y coorganizador con su enlace. Los anotadores llevan el acta desde el móvil, la clasificación se calcula con tus reglas de desempate, la fase final se rellena sola y las familias siguen el torneo en directo. Está en beta abierta y es gratis.</p>
""",
    },
    {
        "slug": "repartir-campos-entrenamiento-club-futbol-base",
        "fecha": "2026-12-31",
        "tema": "futbol-base",
        "apps": ["pitchplan360"],
        "titulo": "Cómo repartir los campos de entrenamiento de un club de fútbol base",
        "desc": "Un método sencillo para coordinadores: horario tipo de temporada, ajustes semanales y cómo comunicarlo a los entrenadores sin cadenas de mensajes.",
        "emoji": "🗓️",
        "cuerpo": """
<p>En muchos clubes de fútbol base hay más equipos que campos. Repartir los entrenamientos es un puzle que el coordinador rehace cada semana: un partido entre semana, un festivo, un equipo que no entrena… Con un método claro, el puzle se resuelve una vez y después solo se ajusta.</p>

<h2>1. Empieza por un horario tipo de temporada</h2>
<p>Antes de pensar en semanas concretas, define la semana «normal»: qué equipo entrena qué día, a qué hora y en qué campo o parte del campo. Ten en cuenta:</p>
<ul>
<li><b>Edades y horarios.</b> Los más pequeños, primero; los mayores, más tarde.</li>
<li><b>Tamaño del espacio.</b> Un equipo de fútbol 7 puede compartir campo con otro; uno de fútbol 11 necesita más espacio.</li>
<li><b>Entrenadores que llevan varios equipos.</b> Que no les coincidan dos entrenamientos a la vez.</li>
</ul>

<h2>2. Ajusta solo lo que cambia cada semana</h2>
<p>Partidos aplazados, festivos, exámenes o un campo en obras: cada semana cambia algo, pero casi nunca todo. Parte siempre del horario tipo y toca solo lo que cambia. Así evitas errores y el horario es fácil de seguir para todos.</p>

<h2>3. Comunícalo una sola vez y a todos</h2>
<p>El clásico problema es que el horario circula en fotos y mensajes sueltos y cada entrenador tiene una versión distinta. Envía cada semana un único documento o mensaje con el horario completo, y marca bien lo que cambia respecto a lo habitual.</p>

<h2>4. Recoge las peticiones de los entrenadores</h2>
<p>Un entrenador quiere cambiar un día, otro necesita medio campo más… Recoge esas peticiones en un único sitio y respóndelas, en vez de resolverlas por mensajes privados que luego nadie recuerda.</p>

<h2>Una app para hacerlo</h2>
<p><b>PitchPlan360</b> es el planificador de entrenamientos de tu club: defines el horario tipo de temporada una vez y lo ajustas cada semana según partidos, festivos o equipos que no entrenan. Asigna los vestuarios sin repetir entre equipos que entrenan seguidos y prepara el PDF por equipos, la hoja de cambios de la semana, el PDF para las familias y el mensaje de WhatsApp. Si ya tienes el horario en Excel, puedes cargarlo. Está en beta abierta y es gratis.</p>
""",
    },
    {
        "slug": "lista-de-deseos-reyes-sin-regalos-repetidos",
        "fecha": "2026-12-31",
        "tema": "celebraciones",
        "apps": ["secretgift360"],
        "titulo": "Lista de deseos para Reyes: cómo evitar regalos repetidos",
        "desc": "Cómo hacer una carta a los Reyes que funcione para toda la familia: qué poner, cómo compartirla y cómo conseguir que nadie regale lo mismo.",
        "emoji": "👑",
        "cuerpo": """
<p>Cada año pasa lo mismo: dos tíos regalan el mismo juego, alguien compra la talla equivocada y la abuela pregunta por WhatsApp qué le apetece al pequeño. Una lista de deseos compartida resuelve casi todo, si se hace bien.</p>

<h2>Qué poner en la lista</h2>
<ul>
<li><b>Ideas de distintos precios.</b> Así cada persona encuentra algo que encaja con lo que quiere gastar.</li>
<li><b>Detalles que evitan errores.</b> Talla, color, modelo o la tienda donde se encuentra. Una foto ayuda mucho.</li>
<li><b>Más ideas que regalos esperados.</b> Si cada uno puede elegir, la sorpresa sigue existiendo.</li>
</ul>

<h2>Cómo compartirla sin perder la sorpresa</h2>
<p>La clave es que cada persona pueda reservar lo que va a regalar, sin que lo vea quien hizo la lista. Así nadie repite y la ilusión del día de Reyes se mantiene. Si son varios para un regalo grande, que puedan apuntarse juntos.</p>

<h2>Para los niños</h2>
<p>Hacer la carta juntos es parte de la magia. Una buena idea es que el niño elija sus deseos y un adulto se encargue de compartir la lista con la familia y de mirar qué está reservado, para que no falte ni sobre nada.</p>

<h2>Guárdala para el año que viene</h2>
<p>Una lista que se conserva sirve para el cumpleaños o para las próximas fiestas: lo que no se regaló sigue siendo una buena idea.</p>

<h2>Una app para hacerlo</h2>
<p><b>SecretGift360</b> te permite hacer tu lista de deseos con fotos, tienda, talla o color y enviarla al grupo en un solo enlace de WhatsApp. Cada uno reserva en secreto lo que regala, solo o entre varios, y nadie repite. Quien la recibe no instala nada ni crea cuenta, y la lista se conserva de un año a otro. Es gratis.</p>
""",
    },
    {
        "slug": "gestion-partido-futbol-base-convocatoria-acta",
        "fecha": "2026-12-31",
        "tema": "futbol-base",
        "apps": ["statbench360"],
        "titulo": "Cómo gestionar un partido de fútbol base como un profesional: de la convocatoria al acta",
        "desc": "El partido completo en un solo sitio: calendario, convocatoria, alineación, sucesos en directo, acta en PDF y estadísticas de toda la temporada. Así se profesionaliza el seguimiento de un equipo de fútbol base.",
        "emoji": "📋",
        "cuerpo": """
<p>En los equipos profesionales, cada partido sigue el mismo proceso: se prepara la convocatoria, se registra todo lo que pasa y al final queda un acta y unos datos con los que trabajar. En fútbol base, muchas veces todo eso vive en un grupo de WhatsApp, una libreta y la memoria del entrenador. Ordenarlo no exige más tiempo: exige hacerlo siempre igual y en un solo sitio.</p>

<h2>1. Antes del partido: calendario y datos</h2>
<p>Empieza por tener el calendario de la temporada a mano, con rival, jornada, fecha y campo de cada partido. Si la federación lo publica en PDF, cárgalo una vez y no tendrás que volver a escribirlo. Cada partido debería tener sus datos básicos antes de empezar: local o visitante, competición, jornada y duración.</p>

<h2>2. La convocatoria</h2>
<ul>
<li><b>Decide titulares, banquillo y no convocados</b> y elige al capitán.</li>
<li><b>Colócalos en la pizarra</b> según la formación: así el equipo sabe su posición antes de llegar.</li>
<li><b>Envíala igual cada semana</b>, por ejemplo como imagen por WhatsApp con el campo, los dorsales, el banquillo y el capitán. Una convocatoria clara evita llamadas y malentendidos con las familias.</li>
<li><b>Planifica los cambios</b> con el minuto previsto, para no improvisar en plena jugada.</li>
</ul>

<h2>3. Durante el partido: todo con su minuto</h2>
<p>Cronómetro, goles, asistencias, tarjetas, cambios y notas, cada suceso con el minuto en el que pasa. Es la base de todo lo demás. Dos reglas lo hacen posible desde la banda: que apuntar cueste un toque y que cualquier error se pueda corregir después sin rehacer el partido. En fútbol 8, añade el control por cuartos: quién juega cada cuarto y quién no llega al mínimo.</p>

<h2>4. Al terminar: el acta</h2>
<p>Al pitido final, el partido debería quedar cerrado con su acta: resultado, alineación, goleadores, asistencias, tarjetas, cambios y minutos de cada jugador. Un acta en PDF se comparte con el club, el cuerpo técnico o las familias, y deja constancia de lo que pasó sin depender de la memoria de nadie.</p>

<h2>5. La temporada: datos para decidir</h2>
<ul>
<li><b>Balance del equipo:</b> victorias, empates, derrotas y goles a favor y en contra.</li>
<li><b>Acumulados por jugador:</b> minutos, goles, asistencias y tarjetas, por competición.</li>
<li><b>Informe de temporada:</b> un resumen para el club o para la reunión de final de curso.</li>
<li><b>Datos compartidos:</b> que el segundo entrenador o el delegado vean lo mismo que tú, con permiso del club, porque son datos de menores.</li>
</ul>
<p>Con todo esto, las conversaciones con jugadores, familias y club se basan en datos y no en impresiones. Esa es la diferencia entre llevar un equipo y gestionarlo.</p>

<h2>Una app para hacerlo</h2>
<p><b>StatBench360</b> reúne todo el proceso en el móvil: carga el calendario de la federación en PDF, prepara la convocatoria en la pizarra y la envía por WhatsApp, registra el partido en directo con un toque y planifica los cambios con aviso. Al terminar genera el acta en PDF y la hoja de cálculo, y guarda las estadísticas e informes de toda la temporada. Funciona sin cobertura, sirve para fútbol 11 y fútbol 8 y es gratis.</p>
""",
    },
    {
        "slug": "regalo-san-valentin-acertar-lista-de-deseos",
        "fecha": "2026-12-31",
        "tema": "celebraciones",
        "apps": ["secretgift360"],
        "titulo": "San Valentín: cómo acertar con el regalo gracias a una lista de deseos",
        "desc": "Pistas para acertar sin preguntar directamente, cómo usar una lista de deseos en pareja sin perder la sorpresa y qué hacer si se te echa el tiempo encima.",
        "emoji": "💘",
        "cuerpo": """
<p>El regalo de San Valentín tiene una dificultad especial: quieres acertar, pero sin preguntar «¿qué quieres?», que quita toda la gracia. Una lista de deseos bien usada resuelve las dos cosas.</p>

<h2>Empieza por las pistas</h2>
<ul>
<li><b>Fíjate en lo que comenta.</b> Ese libro que quiere leer, la crema que se le acabó o el sitio al que le apetece ir.</li>
<li><b>Mira lo que usa a diario.</b> Unos auriculares gastados o una funda rota son una pista clarísima.</li>
<li><b>Piensa en planes, no solo en cosas.</b> Una cena, una escapada o una entrada para un concierto también cuentan, y se recuerdan más.</li>
</ul>

<h2>Una lista de deseos en pareja</h2>
<p>Muchas parejas tienen una lista de deseos siempre abierta: cada uno apunta lo que le gustaría tener, con la talla, el color o la tienda, y el otro elige de ahí cuando quiere. La sorpresa sigue existiendo porque no sabes qué ni cuándo te lo van a regalar.</p>
<p>Si además la compartís con la familia, sirve para el cumpleaños y para Reyes, y nadie repite regalo.</p>

<h2>Si se te echa el tiempo encima</h2>
<ul>
<li>Un plan reservado para ese día vale tanto como un regalo.</li>
<li>Una nota escrita a mano con un detalle pequeño suele emocionar más que algo caro.</li>
<li>Apunta ya en el calendario la fecha del año que viene, con dos semanas de margen.</li>
</ul>

<h2>Una app para hacerlo</h2>
<p><b>SecretGift360</b> te permite hacer tu lista de deseos con fotos, tienda, talla o color, y compartirla con un solo enlace por WhatsApp. Quien la recibe reserva en secreto lo que va a regalar, sin instalar nada ni crear cuenta, y la lista se conserva para otras fechas. Es gratis.</p>
""",
    },
    {
        "slug": "dividir-gastos-cena-viaje-grupo-sin-discusiones",
        "fecha": "2026-12-31",
        "tema": "celebraciones",
        "apps": ["paylist360"],
        "titulo": "Cómo dividir los gastos de una cena o un viaje de grupo sin discusiones",
        "desc": "Reglas claras antes de empezar, plazos de pago y un control sencillo de quién ha pagado: así se organizan las cuentas de un grupo sin perseguir a nadie.",
        "emoji": "💶",
        "cuerpo": """
<p>Organizar la cena de empresa, el viaje con los amigos o el regalo del grupo es lo fácil. Lo difícil viene después: saber quién ha pagado, recordárselo a quien falta y que nadie se sienta incómodo. Con unas reglas claras desde el principio, las cuentas dejan de ser un problema.</p>

<h2>1. Deja claras las cuentas antes de empezar</h2>
<ul>
<li><b>Cuánto paga cada uno.</b> A partes iguales, o distinto si hay niños, quien no bebe o quien solo va a una parte del viaje.</li>
<li><b>Qué incluye.</b> La cena, las bebidas, el alojamiento, la gasolina… Que nadie se lleve sorpresas.</li>
<li><b>Cómo se paga.</b> Transferencia, Bizum o en mano, y a qué cuenta o a qué móvil.</li>
</ul>

<h2>2. Pon plazos, sobre todo en los viajes</h2>
<p>En un viaje suele haber una señal para reservar y el resto más adelante. Divídelo en plazos con fecha límite: una parte para la reserva y otra unas semanas antes de salir. Así nadie tiene que adelantar todo el dinero.</p>

<h2>3. Pide el justificante</h2>
<p>Cuando hay muchas personas, es fácil confundir quién ha pagado. Pedir una captura de la transferencia o del Bizum evita dudas y discusiones al final.</p>

<h2>4. Recuerda los pagos sin perseguir a nadie</h2>
<p>Un recordatorio amable, unos días antes del plazo, funciona mejor que un mensaje en el grupo señalando a quien falta. Y compartir un resumen con el estado de los pagos, solo con totales si se prefiere, mantiene a todos informados sin exponer a nadie.</p>

<h2>5. Cierra las cuentas</h2>
<p>Cuando todo esté pagado, avisa y cierra la lista. Si sobra dinero, decide entre todos qué hacer con él: devolverlo o guardarlo para la próxima.</p>

<h2>Una app para hacerlo</h2>
<p><b>PayList360</b> está pensada para quien organiza y acaba persiguiendo pagos. Pones a la gente, cuánto paga cada uno y los plazos. Cada persona recibe un enlace por WhatsApp, ve solo lo suyo y apunta su pago con el justificante, y tú lo confirmas. Ves de un vistazo quién está al día y puedes reclamar a quien falta con el mensaje ya escrito. Los participantes no instalan nada y es gratis.</p>
""",
    },
    {
        "slug": "que-pelicula-ver-en-familia-navidad",
        "fecha": "2027-01-01",
        "tema": "series-y-pelis",
        "apps": ["sofaclub360"],
        "titulo": "Qué película ver en familia en Navidad: cómo elegir sin discutir",
        "desc": "Vacaciones, sofá lleno y gustos de todas las edades. Un método sencillo para elegir peli en familia en Navidad y Reyes, con niños, adolescentes y abuelos.",
        "emoji": "🎄",
        "cuerpo": """
<p>En vacaciones de Navidad se junta todo: la casa llena, el frío fuera y cada uno con su idea de lo que es una buena película. La pequeña quiere la de siempre, el adolescente pone cara de nada y los abuelos preguntan si es muy larga. Con un poco de orden, elegir puede ser parte del plan.</p>

<h2>Haz la lista antes de sentaros</h2>
<p>El peor momento para buscar una película es cuando ya estáis todos en el sofá. Empieza unos días antes y que cada persona apunte dos o tres títulos que le apetezcan. Así, cuando llegue la noche, no elegís entre todo un catálogo, sino entre diez ideas que ya le gustan a alguien.</p>
<ul>
<li><b>Que apunten todos</b>, también los pequeños. Si no escriben, que te lo dicten.</li>
<li><b>Mezcla</b> algo navideño, algo de risa y algún clásico que los mayores quieran enseñar.</li>
<li><b>Anota quién lo propone.</b> Gusta más una película cuando sabes que es «la de la abuela».</li>
</ul>

<h2>Tres preguntas que descartan la mitad</h2>
<ol>
<li><b>¿Quién está hoy en el sofá?</b> No es lo mismo con los primos pequeños que cuando ya se han acostado.</li>
<li><b>¿Cuánto tiempo tenemos?</b> Con niños, o después de una cena larga, una película de menos de dos horas suele funcionar mejor.</li>
<li><b>¿Dónde está?</b> Comprueba que la tenéis en alguna de vuestras plataformas antes de ilusionar a nadie.</li>
</ol>

<h2>Con niños, mira la edad recomendada</h2>
<p>Una película de animación no siempre es para los más pequeños. Mira la edad recomendada en la ficha de la plataforma y, si tienes dudas, ve el tráiler antes sin ellos. Ten pensada una segunda opción por si a los diez minutos alguien se asusta o se aburre.</p>

<h2>Turnos para que todos ganen</h2>
<ul>
<li><b>Cada noche elige uno.</b> Por orden de edad, empezando por el menor, o por sorteo.</li>
<li><b>Un veto por persona</b> para todas las vacaciones. Si lo gastas el primer día, ya no te queda.</li>
<li><b>Doble sesión.</b> Una corta para los pequeños y, cuando se acuesten, otra para los mayores.</li>
</ul>

<h2>Un plan para cada día de vacaciones</h2>
<ul>
<li><b>Tarde de Reyes:</b> algo corto y tranquilo antes de la cabalgata, que esa noche hay que acostarse pronto.</li>
<li><b>Día de Reyes:</b> un clásico de los que se pueden ver mientras se estrenan los regalos.</li>
<li><b>Tarde de lluvia:</b> maratón de dos capítulos por persona.</li>
<li><b>Última noche de vacaciones:</b> votad la mejor película de la Navidad.</li>
</ul>

<h2>Guarda lo que habéis visto</h2>
<p>Poned nota al terminar, aunque sea del 1 al 5. En las próximas vacaciones sabréis qué gustó de verdad, qué se quedó a medias y qué quedó pendiente.</p>

<h2>Una app para hacerlo</h2>
<p><b>SofaClub360</b> es una lista de series y películas para toda la familia. Mandas un enlace al grupo de WhatsApp y cada uno añade lo que quiere ver, sin instalar nada ni crear cuenta. Por la noche le dices quién está en el sofá, si queréis película o serie y si tiene que durar menos de dos horas, y te propone algo de vuestra lista que no haya visto nadie de los que estáis. Después, cada uno pone su nota. Con niños, puedes filtrar por edad recomendada, y por temática si buscáis algo de risa. Es gratis y sin anuncios.</p>
""",
    },
    {
        "slug": "que-ver-esta-noche-elegir-en-grupo",
        "fecha": "2027-01-01",
        "tema": "series-y-pelis",
        "apps": ["sofaclub360"],
        "titulo": "Qué ver esta noche: cómo elegir serie o película en grupo en cinco minutos",
        "desc": "Por qué cuesta tanto decidir qué ver en pareja o con amigos, y un método de cinco minutos para elegir sin repasar el catálogo entero.",
        "emoji": "🌙",
        "cuerpo": """
<p>Abrís la plataforma, pasáis carátulas, veis tres tráileres y, cuando por fin hay acuerdo, ya es tarde para empezar. El problema no es que falten cosas que ver: es decidir entre demasiadas y a última hora.</p>

<h2>Por qué se hace tan largo</h2>
<ul>
<li><b>Hay demasiado donde elegir.</b> Con miles de títulos, siempre parece que puede haber uno mejor.</li>
<li><b>Nadie quiere imponer.</b> «Lo que tú quieras» alarga la noche más que cualquier desacuerdo.</li>
<li><b>Las recomendaciones se pierden.</b> Aquella serie de la que os hablaron está en un chat de hace dos meses.</li>
</ul>

<h2>El método de los cinco minutos</h2>
<ol>
<li><b>Partid de una lista vuestra</b>, no del catálogo. Con diez o quince títulos pendientes basta.</li>
<li><b>Quitad lo que alguien ya haya visto</b>, salvo que le apetezca repetir.</li>
<li><b>Elegid película o serie.</b> Es la pregunta que más acorta la lista.</li>
<li><b>Poned un límite de tiempo.</b> Si mañana se madruga, nada de más de dos horas.</li>
<li><b>Que salga una propuesta y se acepte.</b> Como mucho, un cambio. El segundo «no» se queda con el mando.</li>
</ol>

<h2>Si os gustan cosas distintas</h2>
<p>No busquéis el título perfecto para todos: repartid. Una noche elige uno y la siguiente, otro. Y probad la regla de los veinte minutos: se ve ese rato sin móviles y, si no convence, se cambia sin reproches.</p>

<h2>La lista se llena entre semana</h2>
<p>El truco está en apuntar en el momento. Te recomiendan algo en el trabajo: a la lista, con el nombre de quien lo dijo. Ves un tráiler que promete: a la lista. El viernes ya no buscáis, solo elegís.</p>

<h2>Una app para hacerlo</h2>
<p><b>SofaClub360</b> tiene un botón que se llama justo así: «¿Qué vemos esta noche?». Le dices quién está, si queréis serie o película, cuánto tiempo tenéis y, si queréis, la temática, la edad y la plataforma, y propone algo de vuestra lista que no haya visto nadie. Si no os convence, «Propón otra». La lista se comparte con un enlace y los demás entran sin instalar nada. También enseña novedades y títulos parecidos a los que más te han gustado. Es gratis y sin anuncios.</p>
""",
    },
    {
        "slug": "alternativas-tv-time-apuntar-series-espanol",
        "fecha": "2027-01-01",
        "tema": "series-y-pelis",
        "apps": ["sofaclub360"],
        "titulo": "Alternativas a TV Time para seguir tus series: cuál elegir según lo que buscas",
        "desc": "TV Time cerró en julio de 2026. Repasamos las alternativas para llevar tus series y películas, qué hace bien cada una y cuál encaja contigo.",
        "emoji": "📺",
        "cuerpo": """
<p>TV Time dejó de funcionar el 15 de julio de 2026 y mucha gente se quedó sin el sitio donde marcaba sus capítulos. Si todavía no has encontrado sustituta, esta guía te ayuda a elegir según cómo ves las series. Un aviso antes de empezar: SofaClub360, que aparece al final, es nuestra, y te decimos también lo que no hace.</p>

<h2>¿Se puede recuperar el historial?</h2>
<p>Solo si descargaste tu archivo de datos antes del cierre. Con ese archivo, algunas apps reconstruyen lo que habías visto. Si no lo guardaste, los datos se borraron y toca empezar de nuevo. En ese caso, no intentes recordarlo todo: apunta lo que estás viendo ahora y lo que tienes pendiente.</p>

<h2>Cuál elegir según lo que buscas</h2>
<ul>
<li><b>Tengo el archivo de TV Time y quiero mi historial:</b> Simkl, Trakt y Next Episode permiten importarlo. Trakt tiene una versión de pago con más funciones.</li>
<li><b>Solo tengo iPhone o iPad y me importa el diseño:</b> Sofa Time está hecha para ellos.</li>
<li><b>Me interesa leer opiniones de otra gente:</b> Serializd es una comunidad centrada en las series, y Letterboxd, en las películas.</li>
<li><b>Lo que quiero es saber dónde se ve cada cosa:</b> JustWatch es, sobre todo, un buscador de plataformas.</li>
<li><b>Busco una web de cine en español:</b> FilmAffinity reúne notas y críticas de películas y series, pensada para el público en español.</li>
<li><b>Quiero una lista con mi pareja, mi familia o mis amigos, sin que nadie se registre:</b> para eso hicimos SofaClub360.</li>
</ul>
<p class="tip">Las apps cambian a menudo. Antes de decidirte, comprueba en su web los precios y si admiten tu archivo.</p>

<h2>Qué mirar antes de mudarte</h2>
<ol>
<li><b>Si pide cuenta</b>, y qué hace con tus datos.</li>
<li><b>Si funciona en todos tus dispositivos.</b> Algunas solo están en una plataforma.</li>
<li><b>Si puedes sacar tus datos.</b> El cierre de TV Time ha enseñado que conviene poder llevártelos.</li>
<li><b>Si la usarás solo o con alguien.</b> Seguir una serie en pareja no es lo mismo que llevar un diario.</li>
</ol>

<h2>Qué hace SofaClub360 y qué no</h2>
<p><b>SofaClub360</b> es una lista compartida de series y películas, en español y sin cuentas. Mandas un enlace y cada persona marca sus capítulos, pone su nota y ve por dónde van los demás. Cuando nadie se decide, propone qué ver esta noche. También hace un ranking con tus notas, que puedes compartir, y, si enciendes los avisos, te dice cuándo sale una temporada nueva de las series que sigues.</p>
<p>Lo que no hace: no importa el archivo de TV Time, no avisa de cada capítulo y no tiene comunidad pública. Si buscas eso, te irá mejor alguna de las anteriores. Está en beta abierta, es gratis y no tiene anuncios.</p>
""",
    },
    {
        "slug": "goya-oscar-2027-fechas-porra-con-amigos",
        "fecha": "2027-01-01",
        "tema": "series-y-pelis",
        "apps": ["sofaclub360"],
        "titulo": "Goya y Óscar 2027: fechas y cómo organizar una porra con amigos",
        "desc": "Cuándo son los Goya y los Óscar de 2027, cómo ver a tiempo las nominadas y las reglas de una porra sencilla para hacer en casa.",
        "emoji": "🏆",
        "cuerpo": """
<p>Entre enero y marzo se juntan las dos grandes noches del cine para quien lo ve desde España. Es la excusa perfecta para ponerse al día y para picarse un poco con los amigos.</p>

<h2>Las fechas de 2027</h2>
<ul>
<li><b>Jueves 21 de enero:</b> se anuncian las nominaciones a los Óscar.</li>
<li><b>Sábado 6 de febrero:</b> gala de los 41 Premios Goya, en el Navarra Arena de Pamplona.</li>
<li><b>Domingo 14 de marzo:</b> gala de la 99 edición de los Óscar, en Los Ángeles. Por la diferencia horaria, en España empieza a medianoche, ya lunes 15.</li>
</ul>
<p>Las nominaciones de los Goya ya se conocen: «La bola negra», de Javier Ambrossi y Javier Calvo, parte con 20, seguida de «El ser querido», de Rodrigo Sorogoyen, con 14, y de «Amarga Navidad», de Pedro Almodóvar, con 9.</p>

<h2>Cómo llegar a la gala con las películas vistas</h2>
<ol>
<li><b>No intentes verlas todas.</b> Elige las nominadas a mejor película y dos o tres que te llamen.</li>
<li><b>Mira cuáles siguen en cines y cuáles están ya en plataformas.</b> Empieza por las del cine, que se van antes.</li>
<li><b>Una por semana.</b> Hasta los Goya quedan cinco fines de semana, y otros cinco más hasta los Óscar.</li>
<li><b>Pon nota al salir.</b> En marzo ya no recordarás qué te pareció la de enero.</li>
</ol>

<h2>Las reglas de la porra</h2>
<ul>
<li><b>Pocas categorías.</b> Con ocho basta: película, dirección, los cuatro premios de interpretación, guion original y canción.</li>
<li><b>Un punto por acierto</b> y tres si aciertas la mejor película.</li>
<li><b>Dos respuestas por persona</b> en mejor película: la que crees que gana y la que debería ganar.</li>
<li><b>Cierre antes de la alfombra roja.</b> Las respuestas, por escrito en el grupo, para que nadie las cambie.</li>
<li><b>Un premio tonto.</b> Quien gana elige la película de la próxima noche. Quien queda último pone la cena.</li>
</ul>

<h2>La noche de la gala</h2>
<p>Los Goya se prestan a cena con amigos. Los Óscar caen de domingo a lunes y de madrugada: si se madruga, mejor quedar el lunes para repasar los aciertos sin mirar antes las noticias.</p>

<h2>Una app para llevar la cuenta</h2>
<p>Con <b>SofaClub360</b> puedes crear una lista solo para la temporada de premios, añadir las nominadas y compartirla con el grupo. Se ve quién ha visto cada una, qué nota le pone y cuáles faltan. En «Descubrir» tienes además las premiadas de la edición anterior. La porra no la lleva la app: para eso, el grupo de WhatsApp. Es gratis y sin cuentas.</p>
""",
    },
    {
        "slug": "lista-series-pendientes-por-que-capitulo-voy",
        "fecha": "2027-01-01",
        "tema": "series-y-pelis",
        "apps": ["sofaclub360"],
        "titulo": "Cómo llevar la lista de series pendientes y no olvidar por qué capítulo ibas",
        "desc": "Un sistema sencillo para tener a raya las series a medias, las pendientes y las recomendaciones, también cuando las ves con otra persona.",
        "emoji": "📝",
        "cuerpo": """
<p>Tres series a medias en dos plataformas, otra que dejaste en verano y una lista de recomendaciones repartida entre notas, chats y capturas de pantalla. Si te suena, no necesitas más memoria: necesitas un solo sitio.</p>

<h2>Tres cajones y ninguno más</h2>
<ul>
<li><b>Pendiente:</b> lo que quieres ver algún día.</li>
<li><b>Viendo:</b> lo que tienes empezado. Procura que no pase de tres o cuatro.</li>
<li><b>Vista:</b> lo que has acabado, con tu nota.</li>
</ul>
<p>Con más categorías acabas ordenando en lugar de viendo.</p>

<h2>Marca el capítulo al terminar, no al volver</h2>
<p>Las plataformas recuerdan por dónde ibas, pero cada una lo suyo, y se lían cuando alguien sigue viendo con tu perfil o cuando te quedas dormido. Marcar el capítulo en tu lista cuando salen los créditos cuesta un segundo y no depende de dónde la veas.</p>

<h2>Si la ves con alguien</h2>
<p>Seguir una serie entre dos tiene una regla de oro: no adelantarse. Ayuda que los dos podáis ver por dónde va el otro. Y si uno se adelanta, que al menos conste.</p>
<ul>
<li>Separad las series «de los dos» de las que cada uno ve por su cuenta.</li>
<li>Si hay meses entre temporadas, leed un resumen antes de volver.</li>
</ul>

<h2>Dejar una serie también vale</h2>
<p>Si llevas tres semanas sin que te apetezca el siguiente capítulo, sácala de «Viendo». Apunta en una frase por qué la dejaste: te evitará empezarla otra vez dentro de un año.</p>

<h2>Apunta quién te la recomendó</h2>
<p>Cuando la acabes, tendrás a quién contárselo. Y con el tiempo sabrás de quién te puedes fiar.</p>

<h2>Una app para hacerlo</h2>
<p><b>SofaClub360</b> funciona con esos tres cajones. Marcas los capítulos con un toque, ves por dónde va cada persona y, si sigues una serie al día, te enseña cuándo ha salido temporada nueva. Puedes encender los avisos para que te llegue al móvil. Sirve para ti solo o para compartirla con un enlace, funciona sin conexión y es gratis, sin anuncios ni cuentas.</p>
""",
    },
]
