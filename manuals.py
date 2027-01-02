# Manuales de uso de cada app (HTML simple). Se generan en /apps/<slug>/manual/
# Cada sección: (ancla, título, contenido HTML)

M = {}

M["statbench360"] = {
"intro": "Todo lo necesario para llevar las estadísticas de tus partidos desde la banda: preparar la convocatoria, anotar en directo y consultar la temporada.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li><b>Abre la app</b> y sigue el asistente: nombre del equipo, categoría y modalidad (Fútbol 11 o Fútbol 8).</li>
<li><b>Carga tus jugadores.</b> Pulsa «Pegar la lista de jugadores» y pega la lista tal como la tengas (una persona por línea, con dorsal si quieres: <i>9 Juan Pérez</i>). Revisa y elige «Sustituir plantilla».</li>
<li><b>Termina el asistente</b> con «Empezar a usar la app». Si tienes el PDF del calendario de la federación, puedes cargarlo en ese momento o más tarde.</li>
</ol>
<p class="tip">Los jugadores sin dorsal o posición llevan un ⚠. Pulsa el lápiz de cada uno para completarlos antes del partido.</p>"""),
("antes", "Antes del partido", """
<ul>
<li><b>Datos del partido</b> (pantalla Inicio): marca si jugáis como LOCAL o VISITANTE, escribe el rival, la competición, la jornada, la fecha y la duración.</li>
<li><b>Calendario:</b> carga el PDF de la federación (o pega su texto), elige tu equipo y toca un partido: se rellenan solos rival, jornada, fecha y campo.</li>
<li><b>Convocatoria:</b> el botón amarillo de la cabecera abre las convocatorias de cada partido. En la pizarra tocas una posición del campo y eliges jugador; también decides banquillo, no convocados y capitán.</li>
<li><b>Enviar la convocatoria:</b> como imagen por WhatsApp (campo, dorsales, banquillo y capitán) o como texto que otro móvil puede importar.</li>
<li>Cuando esté lista, pulsa <b>Cargar en el partido</b> y después <b>Iniciar partido</b>.</li>
</ul>"""),
("directo", "Durante el partido", """
<ul>
<li><b>Cronómetro:</b> Pausar / Reanudar. Sigue contando aunque el móvil se bloquee.</li>
<li><b>Gol, Tarjeta, Cambio, Nota y Gol del rival:</b> se anotan con el minuto actual. Tras anotar aparece un aviso para añadir la asistencia, editar o deshacer.</li>
<li><b>Toca a un jugador</b> para abrir su menú: gol, amarilla, roja, cambio o asistencia. Tocar a un suplente lo mete en un cambio.</li>
<li><b>Vista de campo:</b> muestra a tus titulares según la formación. Activa «Mover jugadores» para recolocarlos.</li>
<li><b>Cambios previstos</b> (Partido → Más): anota cambios futuros con su minuto y la app te lo recuerda con sonido y vibración. El cambio lo confirmas tú.</li>
<li><b>Deshacer último</b> revierte el último suceso, y en la Cronología puedes editar o borrar cualquiera: el marcador y las estadísticas se recalculan solos.</li>
</ul>"""),
("f8", "Fútbol 8", """
<ul>
<li>Se juega por cuartos (2 por parte) con la duración que elijas. «Finalizar cuarto» abre la pausa y desde ahí haces los cambios.</li>
<li>Cada cuarto en el que un jugador está presente cuenta completo. La app avisa de quién no llega al mínimo de cuartos.</li>
<li>Durante el cuarto solo se permite el cambio por lesión. El control de faltas por cuarto avisa a la 5.ª.</li>
</ul>"""),
("final", "Descanso, final y resumen", """
<ul>
<li><b>Ir al descanso</b> y <b>Iniciar 2.ª parte</b>; si te equivocas, puedes volver atrás.</li>
<li><b>Finalizar y guardar</b> cierra el partido y lo guarda en el histórico.</li>
<li>En <b>Resumen</b> tienes las estadísticas de cada jugador (minutos, goles, asistencias, tarjetas), el acta en PDF para compartir y la exportación a hoja de cálculo.</li>
</ul>"""),
("temporada", "Partidos guardados y temporada", """
<ul>
<li><b>Partidos guardados</b> muestra el balance (victorias, empates, derrotas y goles) y cada partido con su cronología.</li>
<li><b>Temporada:</b> acumulados por jugador con filtro por competición, e informe de temporada en PDF.</li>
<li><b>Varios equipos:</b> toca el equipo activo en Inicio para cambiar o añadir otro. Cada equipo guarda su plantilla, calendario y partidos por separado.</li>
</ul>"""),
("online", "Modo online (opcional)", """
<p>Sirve para compartir el histórico y las convocatorias del equipo con un código, sin enviar archivos. Se activa en Ajustes y copias → Modo online. El responsable crea el equipo y obtiene un código de edición (entrenadores) y otro de solo lectura (delegados y familias).</p>
<p class="tip">Quien tenga el código puede ver los datos. Si se filtra, usa «Cambiar códigos». Pide el visto bueno del club: hay datos de menores.</p>"""),
("datos", "Tus datos y copias", """
<ul>
<li>Todo se guarda en tu dispositivo. Si borras los datos del navegador o cambias de móvil, se pierde.</li>
<li><b>Copia completa</b> (Ajustes y copias) guarda partidos, plantilla y convocatorias en un archivo; <b>Importar copia</b> lo recupera en otro móvil.</li>
<li>Puedes poner un <b>PIN</b> para abrir la app.</li>
</ul>"""),
],
}

M["cupplan360"] = {
"intro": "Cómo organizar un torneo con CupPlan360: montar grupos y calendario, seguir cada partido en directo, ayudar a los entrenadores a repartir los minutos y dar a las familias resultados y clasificación al momento.",
"sections": [
("empezar", "Primeros pasos", """
<p class="tip">CupPlan360 está en <b>beta abierta</b>. Si solo quieres probarla, usa datos ficticios: jugadores, equipos y partidos inventados.</p>
<p>El torneo lo crea el organizador. Los demás entran con el enlace que él les envía. Al abrir la app, elige qué quieres hacer:</p>
<ul>
<li><b>Organizar un torneo:</b> pulsa <b>Crear un torneo</b>, o <b>Ya tengo un torneo creado</b> para entrar con tu clave.</li>
<li><b>Me han invitado a un torneo</b> (entrenadores, anotadores y familias): pega el enlace o el código que te ha enviado el organizador. La app reconoce de qué es. Si tocas el enlace directamente, entras sin más pasos.</li>
<li><b>Usarla sin torneo online:</b> para entrenadores que solo quieren repartir los minutos de su equipo.</li>
</ul>"""),
("instalar", "Instalar la app", """
<ul>
<li><b>Android (Chrome):</b> pulsa <b>Instalar la app</b> o, en el menú ⋮, «Instalar aplicación».</li>
<li><b>iPhone o iPad:</b> ábrela en Safari, pulsa Compartir y «Añadir a pantalla de inicio». Después abre la app instalada y pega dentro tu enlace en «Tengo un enlace o código».</li>
<li><b>Ordenador (Chrome o Edge):</b> pulsa el icono de instalar de la barra de direcciones. Es lo más cómodo para organizar.</li>
</ul>
<p>Las familias no necesitan instalar nada.</p>
<p><b>La app de un torneo, aparte:</b> abre en el navegador el enlace que te han enviado y pulsa <b>Instalar</b>. Queda como una app distinta, solo con ese torneo y con su logotipo, aunque ya tengas CupPlan360. Puedes tener varias, una por torneo, y cada una guarda lo suyo. Si eres organizador, lo encuentras en la pestaña <b>Torneo</b> de tu torneo: <b>Instalar como app aparte</b>. El organizador decide si se usa su logotipo en <b>Imagen → Usarlo como icono de la app</b>.</p>
<p class="tip">¿El enlace se abre dentro de CupPlan360 y no te deja instalarlo? Desinstala CupPlan360 y vuelve a instalarla una vez: las versiones antiguas ocupaban todos los enlaces. Antes, comprueba que tienes tu clave de organizador o tu enlace.</p>"""),
("organizador", "Organizar un torneo", """
<p>Al crear el torneo, un asistente te guía en 7 pasos. Con <b>Atrás</b> y <b>Siguiente</b> te mueves por ellos, y con <b>Ver todo</b> sales al resumen. Puedes seguir otro día: se guarda solo.</p>
<ol class="howto">
<li><b>Torneo:</b> escribe el nombre y tu <b>clave de organizador</b> (mínimo 12 letras y números). Guárdala: si la pierdes no se puede recuperar. La tienes siempre en el menú ⚙. Para abrir tu torneo en otro dispositivo solo necesitas esa clave, sin ningún enlace.</li>
<li><b>Imagen (opcional):</b> pon tu logotipo y tus colores.</li>
<li><b>Categorías:</b> crea una por cada competición (Fútbol 7, 8 u 11), con su duración, tamaño de plantilla y reglas de clasificación.</li>
<li><b>Equipos:</b> añádelos de uno en uno, varios a la vez o con <b>Importar Excel</b> (solo se leen dorsal, nombre y club). Reparte los grupos a mano o con <b>Sorteo de grupos</b>.</li>
<li><b>Partidos:</b> pulsa <b>Generar liguilla</b>, indica tus <b>Campos y días</b> y pulsa <b>Repartir horarios</b>. También puedes añadir partidos a mano.</li>
<li><b>Anotadores:</b> añade a cada persona, envíale su enlace y asígnale partidos.</li>
<li><b>Invitar y publicar:</b> envía a cada equipo su enlace por WhatsApp, pulsa <b>Publicar el torneo</b> y comparte el <b>enlace público</b> con las familias.</li>
</ol>
<p>La pestaña <b>Torneo</b> muestra qué está hecho y qué falta. Mientras falte algo, verás <b>Seguir con el asistente</b>. Con el torneo publicado, la app se abre en <b>Seguimiento</b>.</p>
<p class="tip">Cuando todos los equipos hayan enviado su plantilla, pulsa <b>Cerrar todas</b> en Equipos: los dorsales quedan fijos y solo tú puedes cambiarlos.</p>
<p>¿Un equipo no puede enviar su plantilla? Toca el equipo y pulsa <b>Crear la plantilla yo</b>. Puedes pegar la lista completa.</p>
<p>En Partidos, toca uno para ver el resultado y leer las <b>incidencias</b> que apuntó el anotador. Para borrar el torneo y todos sus datos, abre el menú ⚙.</p>"""),
("organizadores", "Organizador: varios organizadores y registro", """
<ul>
<li><b>Invitar a otro organizador:</b> en Torneo, pulsa <b>Invitar a un organizador</b>, escribe su nombre y envíale su enlace. Podrá configurar el torneo como tú. El enlace se muestra una sola vez; si lo pierde, crea uno nuevo.</li>
<li><b>Permisos:</b> invitar a otros y borrar el torneo solo puedes hacerlo tú, salvo que lo marques al invitarle. Toca su nombre para cambiarlo o quitarle el acceso.</li>
<li><b>Resultados:</b> solo los cambia el anotador. Si quieres llevarlo tú, abre el partido y pulsa <b>Anotar yo este partido</b>.</li>
<li><b>Partidos terminados:</b> no se pueden volver a empezar. El anotador puede corregir el acta. Si se finalizó por error, abre el partido y pulsa <b>Reabrir el partido</b>.</li>
<li><b>Registro de cambios:</b> en Seguimiento ves qué se cambió, quién y cuándo. Si alguien corrige un resultado, te sale un aviso.</li>
</ul>
<p class="tip">Si dos organizadores cambian cosas a la vez, se conservan las dos. Si cambian justo lo mismo, vale lo último que se guarde.</p>"""),
("calendario", "Organizador: campos, días y horarios", """
<ol class="howto">
<li>En Partidos, pulsa <b>Campos y días</b>. Escribe el nombre de cada campo y marca a qué se juega en él (F7, F8 o F11).</li>
<li>Añade los días con su hora de inicio y de fin, y los campos disponibles en cada uno. Un día puede ser solo para grupos o para la fase final.</li>
<li>Ajusta las reglas: margen entre partidos, máximo de partidos por equipo y día, y descanso mínimo de un equipo.</li>
<li>Pulsa <b>Repartir horarios</b>. La app coloca los partidos de todas las categorías a la vez, sin que coincidan en campo ni en equipo. La duración sale de cada categoría.</li>
<li>Si algún partido no cabe, te lo dice: añade otro día o campo, o amplía las horas.</li>
</ol>
<p>Para mover un partido suelto, tócalo y cambia el día, la hora o el campo. Si choca con otro, la app te avisa.</p>
<p>Cuando esté listo, pulsa <b>Cerrar</b> en «Cerrar el calendario». Ya no se podrán generar ni borrar partidos por error, pero sí mover uno suelto y cambiar su anotador.</p>
<p class="tip">Los partidos ya jugados no se tocan al generar la liguilla ni al repartir horarios.</p>"""),
("fasefinal", "Organizador: clasificación y fase final", """
<ul>
<li><b>Reglas de la clasificación:</b> en Categorías, pulsa <b>Editar</b>. Elige los puntos y el orden de los desempates: uno ya preparado (Habitual, Santa Ponsa Cup o Primero la diferencia de goles) o a medida. Puedes aplicarlas a todas las categorías a la vez.</li>
<li><b>Empates sin resolver:</b> si las reglas no separan a dos equipos cuando termina el grupo, la app te avisa en Partidos. Ordénalos tú o por sorteo.</li>
<li><b>Fase final:</b> en Partidos, pulsa <b>Crear la fase final</b>, elige cuántos equipos se clasifican y si hay partido por el tercer puesto. Después reparte sus horarios.</li>
<li><b>Los cruces se rellenan solos</b> al terminar cada grupo y cada ronda. Los equipos ya pueden enviar su alineación.</li>
<li><b>Cambiar un cruce:</b> toca el partido y elige otra plaza o un equipo fijo.</li>
</ul>
<p>El cuadro se ve en Clasificación y lo ven todos los que tienen el enlace público.</p>"""),
("seguimiento", "Organizador: anotadores, alineaciones y seguimiento", """
<ul>
<li><b>Asignar anotadores:</b> por campo (si marcas a varias personas, se reparten los partidos) o por partidos, eligiéndolos de una lista. Cada partido lo lleva una sola persona.</li>
<li><b>Pedir alineaciones:</b> elige el día o la jornada. Los entrenadores ven el aviso al abrir la app, y puedes enviarles por WhatsApp un enlace que abre directamente la alineación de ese partido.</li>
<li><b>Seguimiento:</b> con <b>Partidos</b>, <b>Resultados</b> y <b>Clasificación</b> cambias de vista. Elige la categoría arriba o busca un equipo por su nombre. Verás qué alineaciones faltan, qué partidos están en juego y cómo va cada grupo. Toca un partido para ver goles, tarjetas, MVP, alineaciones e incidencias.</li>
</ul>"""),
("nombres", "Mostrar u ocultar los nombres de los jugadores", """
<p>El enlace público muestra el nombre y el dorsal en goles, tarjetas, MVP y goleadores. Si prefieres que solo se vea el dorsal, entra como organizador en <b>Partidos → Publicación</b> y pulsa <b>Ocultar los nombres (solo dorsal)</b>. Puedes volver a mostrarlos cuando quieras.</p>
<p class="tip">Si los jugadores son menores, asegúrate de tener permiso antes de mostrar sus nombres.</p>"""),
("equipo", "Entrenadores: tu equipo en el torneo", """
<ol class="howto">
<li>Abre el enlace de tu equipo.</li>
<li>Crea la <b>plantilla</b> con dorsal y nombre. Puedes cambiarla hasta que el organizador la cierre.</li>
<li>En uno de tus partidos, pulsa <b>Alineación</b>, elige titulares y banquillo y pulsa <b>Enviar alineación</b>. Mientras no la envíes, se guarda como propuesta en tu móvil. Después puedes cambiarla hasta que el anotador la cierre, normalmente 15 minutos antes.</li>
<li>Cuando se cierra, los dos entrenadores ven las dos alineaciones.</li>
</ol>
<p><b>Minutos y cambios</b> es otra pantalla, opcional: ves al equipo en el campo, planificas los cambios y sigues los minutos de cada jugador en todo el torneo. Empieza con la alineación que ya hayas hecho, y lo que cambies ahí no modifica la oficial. Es privado: no se publica en el torneo.</p>
<p class="tip">El enlace de tu equipo permite cambiar la plantilla. Compártelo solo con tu cuerpo técnico; para las familias está el enlace de seguimiento.</p>"""),
("anotador", "Anotadores: llevar el acta", """
<ol class="howto">
<li>Abre tu enlace: verás todo el calendario y podrás entrar en los partidos que te han asignado.</li>
<li>Revisa las alineaciones: 🟢 recibida, ⚪ falta. Si un equipo no la ha enviado, escríbela tú.</li>
<li>Unos 15 minutos antes, pulsa <b>Cerrar alineaciones</b>.</li>
<li>Pulsa <b>Empezar el partido</b> y anota goles y tarjetas. Los cambios son opcionales.</li>
<li>Al acabar cada parte, pulsa <b>Terminar</b>. La siguiente empieza en su minuto: con partes de 20, la segunda en el 20. Un gol en el añadido aparece como 20+2.</li>
<li>Si hay empate y la categoría lo permite, verás <b>Jugar la prórroga</b> y <b>Tanda de penaltis</b>. El resultado se muestra como 1 – 1 (3-2). La tanda no suma goles ni goleadores.</li>
<li>Con <b>Finalizar partido</b> eliges el MVP y apuntas las incidencias, que solo veis el organizador y tú.</li>
<li>¿Un error después de finalizar? Pulsa <b>Corregir el acta</b>, cámbialo y guarda. El partido no se puede volver a empezar y el organizador verá el cambio.</li>
</ol>
<p class="tip">Sin cobertura puedes seguir anotando: se guarda en el móvil y se envía al recuperar la conexión. Para guardar o cerrar alineaciones sí hace falta conexión.</p>"""),
("familias", "Familias: seguir el torneo", """
<p>Abre el enlace público que te envíe el organizador o tu entrenador. Verás los partidos, los resultados en directo, la clasificación y los goleadores, y puedes filtrar por categoría y equipo. Toca un partido para ver sus goles y tarjetas.</p>
<p><b>Busca tu equipo</b> y tócalo: la app lo recuerda y te enseña solo sus partidos. Con <b>Quitar</b> vuelves a verlos todos.</p>"""),
("avisosmovil", "Avisos en el móvil", """
<p>Llegan aunque tengas la app cerrada. Pulsa <b>Activar avisos</b> en tu pantalla principal (en Seguimiento, si eres organizador), elige cuáles quieres y acepta el permiso del móvil.</p>
<ul>
<li><b>Organizador:</b> actas corregidas después del final, partidos reabiertos e incidencias.</li>
<li><b>Anotador:</b> cerrar las alineaciones 15 minutos antes, y partidos nuevos o que cambian.</li>
<li><b>Entrenador:</b> alineación pendiente o pedida, y cambios de día, hora o campo.</li>
<li><b>Familias:</b> inicio, goles y final de los equipos que elijas.</li>
</ul>
<p class="tip">Solo avisan los torneos publicados. Pueden tardar un minuto. En iPhone funcionan con la app instalada en la pantalla de inicio. Para quitarlos: <b>Cambiar los avisos → Desactivar</b>.</p>"""),
("estadisticas", "Usarla solo para tu equipo", """
<p>En la pantalla de entrada elige <b>Usarla sin torneo online</b> y sigue los tres pasos. Es privado y no crea ningún torneo:</p>
<ol class="howto">
<li><b>Los partidos que juegas:</b> competición, modalidad, número de partes y minutos de cada una.</li>
<li><b>La plantilla:</b> pega la lista de jugadores, uno por línea, con dorsal y posición si quieres (<i>1 Hugo Martín POR</i>). También puedes importarla de StatBench360.</li>
<li><b>Tu equipo y el calendario:</b> escribe el nombre de tu equipo y pega el calendario del organizador. Admite el formato habitual: grupo, día y partidos con hora y campo.</li>
</ol>
<p class="tip">Ejemplo de calendario:<br><code>Grupo A<br>Sábado 19/12<br>09:00 CD Son Ferrer - CE Andratx (Campo 1)</code></p>"""),
("planificar", "Planificar los minutos de un partido", """
<ol class="howto">
<li>En Inicio pulsa <b>Planificar próximo partido</b> (o toca cualquier partido de la lista).</li>
<li>Elige la <b>formación</b> y coloca a los titulares. Puedes arrastrar fichas o usar «Mover de posición».</li>
<li>Toca a un jugador del campo para abrir su ficha y planificar su <b>cambio</b>: quién entra y en qué minuto. Puedes hacer varios cambios en el mismo minuto.</li>
<li>Si prefieres una propuesta, abre <b>Proponer cambios automáticos</b>, elige «Todos parecido» o «Titulares juegan más» y revisa el resultado.</li>
<li>Mueve la <b>barra de minutos</b> para ver quién está en el campo en cada momento y cuántos minutos lleva cada uno.</li>
<li>Pulsa <b>Marcar como planificado</b>.</li>
</ol>
<p class="tip">Cada jugador muestra los minutos de hoy y, entre paréntesis, los acumulados en partidos anteriores. Un borde rojo indica quien lleva menos minutos.</p>"""),
("convocatoria", "Convocatoria para el organizador", """
<p>Desde el plan, <b>📨 Convocatoria</b> genera titulares, banquillo y capitán con dorsales para enviarla en PDF o por WhatsApp. Al enviarla, el capitán queda fijado (se puede reabrir).</p>"""),
("directo", "Partido en directo", """
<ul>
<li>Pulsa <b>Empezar partido</b>: se activan el cronómetro y los avisos de cada cambio planificado (sonido y vibración, en el minuto o unos minutos antes).</li>
<li>Los avisos solo recuerdan: cada cambio se confirma con «Confirmar cambio ahora».</li>
<li>Botones de <b>Gol, Tarjeta, Cambio, Nota y Gol del rival</b>, igual que en StatBench360. La cronología se puede editar y todo se recalcula.</li>
<li>Al terminar, el <b>acta</b> con las estadísticas por jugador se envía en PDF, texto o CSV.</li>
</ul>
<p class="tip">Los avisos suenan con la app abierta y la pantalla encendida.</p>"""),
("minutos", "Minutos y clasificación", """
<ul>
<li>La pestaña <b>Minutos</b> ordena a los jugadores de más a menos minutos en el torneo, con goles, asistencias y tarjetas.</li>
<li>La pestaña <b>Grupos</b> muestra la clasificación, que se actualiza al finalizar cada partido.</li>
<li>Si juegas varios partidos el mismo día, la app lo avisa y el plan tiene en cuenta el cansancio.</li>
</ul>"""),
("ajustes", "Ajustes útiles", """
<ul>
<li><b>Reglas de cambios:</b> ilimitados o máximo de 3, 5, 7 o 9, y si el sustituido puede volver a entrar.</li>
<li><b>Duración</b> configurable por torneo, por fase y por partido.</li>
<li><b>Online para familias</b> (opcional): un enlace de solo lectura con los resultados y la clasificación que llevas tú. Este enlace nunca publica jugadores ni minutos; es distinto del enlace público del organizador.</li>
<li><b>Invitar al cuerpo técnico</b> (opcional): comparte plantilla, planes y partidos entre los móviles del equipo.</li>
</ul>"""),
("datos", "Tus datos", """
<ul>
<li><b>Tus estadísticas y minutos</b> se guardan en tu dispositivo. Exporta una copia (.json) de vez en cuando para no perderla y para pasarla a otro móvil.</li>
<li><b>El torneo online</b> (equipos, plantillas, partidos, alineaciones y actas) se guarda en la nube. El organizador puede borrarlo desde la app; si pasa 12 meses sin ningún cambio, se borra solo.</li>
</ul>
<p>Tienes todos los detalles en la <a href="/privacidad#cupplan360">política de privacidad</a>.</p>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>«Enlace no válido» o «Código incorrecto»:</b> el organizador ha cambiado el código o el enlace llegó cortado. Pídele uno nuevo.</li>
<li><b>«Demasiados códigos equivocados desde esta conexión»:</b> es una protección. Espera 15 minutos. Si estás en una wifi compartida, prueba con los datos del móvil.</li>
<li><b>«El anotador ya ha cerrado las alineaciones»:</b> ya no puedes cambiar la tuya. Habla con él antes de que empiece el partido.</li>
<li><b>«El organizador ha cerrado las plantillas»:</b> solo él puede cambiarlas. Pídele la corrección.</li>
<li><b>Hay partidos pendientes de enviar:</b> no cierres la sesión del anotador; se enviarán solos al volver la conexión.</li>
<li><b>No llegan los avisos:</b> comprueba que siguen activados en la app y que el móvil permite las notificaciones. El ahorro de batería puede retrasarlos.</li>
</ul>"""),
("actualizaciones", "Actualizaciones", """
<p>La app se actualiza sola. Al entrar después de un cambio te avisa y puedes tocar <b>Ver novedades</b>. La versión que usas aparece en el pie.</p>"""),
],
}

M["pitchplan360"] = {
"intro": "Cómo organizar el uso de los campos de tu club durante toda la temporada y ajustarlo cada semana sin rehacer el horario.",
"sections": [
("idea", "La idea", """
<p>PitchPlan360 trabaja con dos niveles:</p>
<ul>
<li><b>Horario tipo de la temporada:</b> en qué campo, día y franja entrena cada equipo normalmente.</li>
<li><b>Semana:</b> cada semana parte del horario tipo y solo cambias lo que sea distinto (partidos, festivos, equipos que no entrenan).</li>
</ul>
<p>Al mover un equipo, eliges si el cambio es <b>solo esta semana</b> o <b>a partir de ahora</b>.</p>"""),
("configurar", "Configurar el club", """
<p class="tip">La primera vez, la app trae cargado un <b>club de ejemplo ficticio</b> (equipos, campos y horarios inventados) para que puedas probarla. Un aviso amarillo lo recuerda mientras esos datos estén cargados. Sustitúyelos por los de tu club con estos pasos, o cárgalos todos de una vez con la <a href="#plantilla">plantilla Excel de equipos y campos</a>.</p>
<ol class="howto">
<li>En <b>Campos y franjas</b> define tus campos y las franjas horarias de cada día. Cada campo tiene espacios (por ejemplo, un campo de F11 se divide en 4 espacios de F8; un equipo de F11 ocupa 2).</li>
<li>En <b>Equipos</b> añade los equipos del club, cuántos entrenos hacen por semana y en qué horario pueden entrenar.</li>
<li>Vuelve a <b>Horario → Horario tipo de la temporada</b> y usa <b>Optimizar</b> o <b>Completar pendientes</b> para que la app proponga una colocación. Después ajusta a mano lo que quieras.</li>
</ol>"""),
("plantilla", "Cargar equipos y campos desde Excel", """
<p>Si no quieres escribir a mano todos los equipos y franjas, usa la plantilla Excel:</p>
<ol class="howto">
<li>En el menú <b>☰ Más</b>, toca <b>Descargar plantilla de equipos y campos</b>. También está en el apartado «Cómo rellenar esta tabla» de Equipos y de Campos y franjas. La plantilla ya trae los datos que tienes en la app.</li>
<li>Rellénala o corrígela en Excel, Google Sheets o LibreOffice. No cambies los títulos de las columnas ni el nombre de las hojas.</li>
<li>Vuelve a la app y toca <b>☰ Más → Cargar equipos y campos desde Excel</b>.</li>
<li>La app te enseña un resumen: cuántos equipos son nuevos, cuántos se actualizan y cómo quedan los campos. Si hay errores, te dice la hoja, la fila y qué corregir, y no cambia nada hasta que el archivo esté bien.</li>
<li>Toca <b>Aplicar</b>. Los entrenos que ya tenías en el horario se mantienen. Si no te convence, usa <b>Deshacer</b>.</li>
</ol>
<p class="tip">Los equipos se reconocen por su nombre: si un equipo del Excel ya existe en la app se actualiza, y si no, se crea. Los equipos que no estén en el Excel solo se borran si lo marcas expresamente al cargar.</p>
<h3>Hoja Campos</h3>
<p>Una fila por campo. Los campos se reconocen por su orden: la primera fila es el primer campo de la app. Puedes cambiar los campos o añadir otros nuevos, pero no quitarlos desde el Excel.</p>
<table class="ref ref-ej"><thead><tr><th>Columna</th><th>Qué poner</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td>Campo</td><td>Nombre del campo.</td><td>Campo césped</td></tr>
<tr><td>Capacidad (espacios F8)</td><td>Cuántos equipos de F8 caben a la vez, de 1 a 8. Un equipo de F11 ocupa 2.</td><td>4</td></tr>
<tr><td>Franja 1 … Franja 5</td><td>Inicio y fin de cada franja. Cada campo tiene siempre 5 franjas.</td><td>16:00–17:20</td></tr>
<tr><td>No disponible</td><td>Días y franjas en que no se puede usar el campo: letra del día y número de franja.</td><td>L5 X5</td></tr>
</tbody></table>
<h3>Hoja Equipos</h3>
<p>Una fila por equipo. Solo son obligatorias Equipo, Categoría y Entrenos/semana; lo que dejes vacío toma el valor habitual.</p>
<table class="ref ref-def"><thead><tr><th>Columna</th><th>Qué poner</th><th>Si se deja vacío</th></tr></thead><tbody>
<tr><td>Equipo</td><td>Nombre del equipo. No se puede repetir.</td><td>Obligatorio</td></tr>
<tr><td>Categoría</td><td>Escoleta, Prebenjamín, Benjamín, Alevín, Infantil, Cadete o Juvenil. Da igual con o sin acentos.</td><td>Obligatorio</td></tr>
<tr><td>Formato</td><td>F8 o F11.</td><td>F11 en Infantil, Cadete y Juvenil; F8 en el resto</td></tr>
<tr><td>Espacios</td><td>Cuánto campo ocupa, en espacios de F8: 1, 2 o 0,5 si comparte espacio con otro equipo.</td><td>1 en F8, 2 en F11</td></tr>
<tr><td>Entrenos/semana</td><td>Entrenos fijos por semana, de 0 a 5.</td><td>Obligatorio</td></tr>
<tr><td>2+1</td><td>Sí si, además, entrena un viernes cada dos semanas (semanas A y B alternas).</td><td>No</td></tr>
<tr><td>Femenino</td><td>Sí para mostrarlo con el color de los equipos femeninos.</td><td>No</td></tr>
<tr><td>Vestuarios</td><td>1, 2 o S/V (sin vestuario).</td><td>1</td></tr>
<tr><td>Vestuario fijo</td><td>Sí si la app no debe cambiarle el vestuario por su cuenta.</td><td>No</td></tr>
<tr><td>Entrenador</td><td>Los equipos con el mismo entrenador nunca coinciden el mismo día y franja.</td><td>Sin entrenador</td></tr>
<tr><td>Días</td><td>Días en que puede entrenar: L M X J V.</td><td>Todos</td></tr>
<tr><td>Franjas</td><td>Franjas en que puede entrenar, por número: 1 2 3 o 1-3.</td><td>Todas</td></tr>
</tbody></table>
<h3>Hoja Club</h3>
<p><b>Número de vestuarios</b> del club, de 1 a 20. Un vestuario acoge a un equipo de F11 o a dos de F8 a la vez.</p>
"""),
("referencia", "Qué significa cada campo", """
<p>En la app, toca la <b>i</b> junto a cada columna para ver su explicación sin salir de la pantalla, o abre «Cómo rellenar esta tabla».</p>
<h3>Equipos</h3>
<ul>
<li><b>Formato y Espacios:</b> el espacio se mide en espacios de F8. Un F8 ocupa 1 y un F11 ocupa 2. Pon ½ si dos equipos comparten un espacio.</li>
<li><b>Entrenos/sem:</b> entrenos fijos que la app intentará colocar cada semana.</li>
<li><b>2+1:</b> además de sus entrenos fijos, entrena un viernes cada dos semanas (semanas A y B).</li>
<li><b>Vestuarios y Vestuario fijo:</b> cuántos vestuarios necesita y si la app puede cambiárselo o no.</li>
<li><b>Entrenador:</b> evita que dos equipos con el mismo entrenador coincidan a la misma hora.</li>
<li><b>Días y Franjas:</b> cuándo puede entrenar el equipo; en verde, lo que el optimizador puede usar. Las franjas van por orden (1.ª a 5.ª); mantén el dedo o el ratón sobre cada botón para ver las horas de cada campo.</li>
<li><b>Asignados:</b> entrenos colocados frente a los que necesita.</li>
</ul>
<h3>Campos y franjas</h3>
<ul>
<li><b>Capacidad:</b> cuántos equipos de F8 caben a la vez.</li>
<li><b>Franjas horarias:</b> inicio y fin de cada una de las 5 franjas.</li>
<li><b>Celdas no disponibles:</b> días y franjas en que el campo no se puede usar.</li>
<li><b>Número de vestuarios:</b> total del club. Un vestuario acoge a un F11 o a dos F8 a la vez.</li>
</ul>
"""),
("horario-excel", "Cargar un horario desde Excel", """
<p>Si ya tienes el horario del club en una hoja de cálculo, cárgalo con <b>☰ Más → Cargar horario desde Excel</b> (.xlsx, .xls, .ods o .csv). La app reconoce este formato:</p>
<ul>
<li>Una fila con los días <b>LUNES, MARTES, MIÉRCOLES, JUEVES, VIERNES</b> como cabecera.</li>
<li>A la izquierda, la hora de inicio de cada franja (por ejemplo, 16:00). Debe parecerse a las franjas del campo, con hasta 20 minutos de diferencia.</li>
<li>Una fila que empiece por <b>CAMPO</b> antes del horario de cada campo. Si contiene PEQUEÑO, PETIT o F8, se asigna al campo pequeño.</li>
<li>En cada celda, el nombre del equipo, y si quieres el vestuario detrás: <i>Alevín A 3</i>, <i>Cadete B 1-2</i> o <i>Benjamín C S/V</i>. Se admiten abreviaturas como ALV, BENJ, INF, CAD, JUV o FEM.</li>
</ul>
<p>Antes de aplicar, la app te pide emparejar los nombres que no reconoce con tus equipos y elegir si el horario sustituye al horario tipo o solo afecta a una semana. Para que reconozca los nombres, carga antes tus equipos con la <a href="#plantilla">plantilla de equipos y campos</a>.</p>
"""),
("horario-tipo", "Editar el horario tipo", """
<ul>
<li><b>Arrastra un equipo</b> a otra celda o tócalo para editarlo.</li>
<li><b>Reoptimizar moviendo lo mínimo</b> recoloca solo lo necesario cuando cambias algo.</li>
<li><b>Resaltar equipo</b> te ayuda a ver dónde entrena cada uno. Los colores indican la categoría.</li>
<li>Si la app detecta un problema (por ejemplo, un equipo que entrena dos veces el mismo día), te avisa con «Revisar el horario tipo» y puedes elegir <b>Arreglar</b> o <b>Dejar así</b>.</li>
</ul>"""),
("semana", "El trabajo de cada semana", """
<ol class="howto">
<li>En <b>Horario → Semana</b>, navega con ‹ › hasta la semana que quieres preparar.</li>
<li>Añade lo que cambia: <b>+ Partido</b>, <b>+ Festivo</b> o <b>+ No entrena</b>.</li>
<li>La app recoloca lo afectado y lo marca <b>por revisar</b>. Revisa cada propuesta y confírmala o muévela a mano.</li>
<li>Arriba ves el resumen: entrenos de la semana, pendientes de decidir, problemas y equipos que no entrenan.</li>
<li>En <b>Cambios</b> tienes la lista de todo lo que difiere del horario tipo.</li>
</ol>
<p class="tip">Usa la vista <b>Día</b>, <b>3 días</b> o <b>Semana</b> según la pantalla, y filtra por equipo para comprobar el horario de uno concreto.</p>"""),
("compartir", "Compartir el horario", """
<ul>
<li><b>PDF</b> genera el horario de la semana listo para imprimir o enviar.</li>
<li><b>💬 WhatsApp</b> prepara un mensaje con los entrenos y los cambios.</li>
<li><b>↶ Deshacer</b> revierte el último cambio.</li>
</ul>"""),
("datos", "Tus datos y copias", """
<p>Los datos se guardan en el navegador de cada dispositivo: el móvil y el ordenador tienen datos separados.</p>
<ul>
<li><b>Copia de seguridad:</b> Campos y franjas → Copiar datos (JSON). Guarda ese texto.</li>
<li><b>Pasar a otro dispositivo:</b> pega el texto en Campos y franjas → Importar datos pegados.</li>
</ul>"""),
],
}

M["time360"] = {
"intro": "Cómo contar tus horas por proyecto, saber lo que te cuesta cada uno y preparar propuestas para tus clientes.",
"sections": [
("empezar", "Primeros pasos: el Maestro", """
<ol class="howto">
<li><b>Tu nómina y tu jornada:</b> en Maestro pon tu nómina neta y tus horas por semana. La nómina queda oculta; solo verás el coste por hora estimado.</li>
<li><b>Tu empresa:</b> nombre, contacto y logo. Saldrán en las propuestas, presupuestos e informes.</li>
<li><b>Crea tus proyectos:</b> nombre y cliente, y pulsa «Crear proyecto». El código se asigna solo.</li>
</ol>
<p class="tip">El recorrido inicial se puede repetir desde el Maestro cuando quieras.</p>"""),
("contador", "Contar el tiempo", """
<ul>
<li>En <b>Contador</b>, elige el proyecto y pulsa <b>Iniciar</b>. Te preguntará qué tarea vas a realizar.</li>
<li>Si olvidaste iniciarlo, cambia «Empezó a las».</li>
<li>Al cambiar de proyecto se para el contador del anterior.</li>
<li><b>Café, Pausa, Deporte, Comer u Otros</b> paran el proyecto y cuentan la pausa aparte. <b>Finalizar día</b> lo cierra todo y te da el resumen.</li>
<li><b>Añadir horas:</b> si no pusiste el contador, añade las horas con inicio y fin o solo la duración.</li>
</ul>
<p class="tip">Si no detecta actividad durante un rato, la app te pregunta si sigues trabajando para no contar horas no productivas.</p>"""),
("planificar", "Planificar y presupuestar", """
<ul>
<li>En <b>Planificar</b>, estima un proyecto por total de horas o por fechas con el calendario laboral de tu comunidad autónoma.</li>
<li>Suma licencias y otros costes y compara después lo planificado con lo real.</li>
<li><b>Propuesta para el cliente:</b> rellena objetivo, alcance, entregables y beneficios y genera una presentación en PDF o PowerPoint con tu logo y el del cliente.</li>
</ul>"""),
("proyectos", "Proyectos e informes", """
<ul>
<li>En <b>Proyectos</b> ves las horas reales y el coste de cada proyecto, en curso o cerrados.</li>
<li><b>Informe</b> muestra tareas, pausas y motivos. Al <b>cerrar</b> un proyecto obtienes su informe final.</li>
<li>Puedes generar <b>listados de horas en PDF</b>.</li>
</ul>"""),
("equipo", "Nube y trabajo en equipo (opcional)", """
<ul>
<li>Entra con tu usuario en el Maestro para tener el mismo histórico en cualquier ordenador.</li>
<li>Con la nube conectada, pulsa <b>Compartir</b> en un proyecto para invitar por email. Las horas de todos se suman y veis el avance global.</li>
</ul>"""),
("instalar", "Instalar y actualizar", """
<p>Time360 se instala en Windows, Mac y en el móvil desde el navegador. Cuando hay una versión nueva, la app te avisa con un botón para actualizar.</p>
<p class="tip">Haz de vez en cuando una copia de seguridad (Maestro → Descargar copia).</p>"""),
],
}

M["shoplist360"] = {
"intro": "Cómo compartir la lista de la compra con tu familia o tu piso, organizar cestas especiales y repartir los gastos.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Al abrir la app por primera vez escribe <b>tu nombre</b> y el de <b>tu primer grupo</b> (familia, piso, amigos…). Si te han invitado, pulsa el enlace de invitación.</li>
<li>¿Quieres verla antes? Pulsa <b>Ver un ejemplo antes</b>.</li>
<li><b>Instálala</b> con el botón de descarga de la cabecera: en el móvil se usa desde la app instalada.</li>
</ol>"""),
("cestas", "Cestas", """
<ul>
<li><b>+ Nueva cesta:</b> elige <b>Compra semanal</b> (la lista de siempre) o <b>Cesta especial</b> (con fecha y ocasión, como los regalos de Navidad; se cierra al acabar).</li>
<li>Cada cesta pertenece a un grupo o es <b>Solo yo</b>. Solo las personas de ese grupo la ven.</li>
<li>Con <b>Hacer copia</b> repites una cesta; en <b>Más…</b> cambias nombre o fecha, cierras o reabres.</li>
</ul>"""),
("productos", "Añadir y comprar", """
<ul>
<li>Escribe en <b>+ Añadir producto</b> y pulsa Intro. Puedes poner varios separados por comas («leche, pan, huevos») y la cantidad en el texto («2 kg naranjas»).</li>
<li>Debajo salen los <b>comprados otras veces</b>: tócalos para volver a añadirlos.</li>
<li><b>Toca comprar:</b> la app aprende cada cuánto compráis cada producto y te sugiere lo que toca.</li>
<li><b>Dictar:</b> pulsa el micrófono y di lo que necesitas.</li>
<li>Toca el <b>círculo</b> al comprarlo: pasa a «En el carro» y queda anotado quién y cuándo.</li>
<li>Toca el nombre de un producto para cambiar cantidad, nota, precio o <b>quién lo compra</b>. El filtro «Lo mío» muestra solo lo que te toca.</li>
</ul>"""),
("recetas", "Recetas", """
<ul>
<li><b>Desde un enlace:</b> en la pestaña <b>Recetas</b> busca un plato en Internet, pega el enlace de la receta y pulsa «Leer ingredientes».</li>
<li><b>Del recetario:</b> elige entre más de 100 recetas que funcionan sin conexión, con los platos típicos de cada zona: escudella, sopes mallorquines, fabada, pulpo a la gallega, marmitako, papas arrugadas…</li>
<li><b>Típico estos días:</b> elige tu zona y verás los platos de temporada. Toca uno para abrir su receta.</li>
<li>La app ajusta las cantidades a las personas que digas, desmarca lo que suele haber en casa y tú eliges a qué cesta van los ingredientes.</li>
</ul>
"""),
("gastos", "Gastos y reparto", """
<ul>
<li>Activa «Apuntar precios y repartir gastos» al crear la cesta o en Más….</li>
<li>Pon el precio al añadir o al tachar. Cuando todo tiene precio, la app calcula <b>quién paga a quién</b>.</li>
<li>Puedes incluir <b>personas sin app</b> (la abuela, un amigo…) solo para esa cesta.</li>
<li>En las cestas de <b>Gastos de viaje</b> apuntas gastos en cualquier moneda y la app los pasa a euros con el cambio oficial del BCE.</li>
<li><b>¿Hay que reunir dinero antes de salir?</b> Usa <a href="/apps/paylist360/">PayList360</a>. Tienes el enlace en la cesta de viaje mientras esté vacía. Al acabar, PayList360 te abre aquí la cesta con el nombre y la fecha del viaje.</li>
</ul>"""),
("grupos", "Grupos, invitaciones y avisos", """
<ul>
<li>En <b>Grupos</b> invitas por WhatsApp o directamente a alguien que conoces, ves los miembros y sales o quitas a alguien.</li>
<li>La <b>campana</b> muestra los cambios de los demás desde tu última visita, y <b>Actividad</b> guarda todo lo que ha pasado.</li>
<li><b>Recordatorios:</b> en una cesta, ⏰ Recordar avisa a ti o a todo el grupo el día y la hora que elijas.</li>
<li><b>Platos típicos:</b> el saludo del inicio te propone un plato de estos días. En <b>Recetas</b> → <b>Típico estos días</b> eliges tu zona (Cataluña, Baleares, Galicia…) y ves los platos de temporada; toca uno y te preparamos la lista con sus ingredientes. La zona se guarda en tu móvil; si tienes encendidos los recordatorios de temporada, también se usa para enviarte una vez al mes un plato típico de tu zona.</li>
<li><b>Recordatorios de temporada:</b> en <b>Grupos</b> → <b>Avisos en el móvil</b> están activados unos pocos avisos al año para preparar con tiempo la compra de Navidad, el verano, la vuelta al cole o Todos los Santos. Solo llegan si has permitido los avisos de la app, nunca de noche y no te llegan si ya has usado la app esos días. Para quitarlos, desmarca la casilla.</li>
<li><b>Enviar</b> una cesta en PDF o como texto, para quien no tenga la app.</li>
</ul>"""),
("datos", "Sin cobertura, varios móviles y copias", """
<ul>
<li>Funciona sin conexión: los cambios se envían solos al volver la cobertura.</li>
<li>En otro móvil, entra con una invitación y elige «Soy …» para seguir siendo la misma persona.</li>
<li>En Grupos → Copias de seguridad guardas todo en un archivo y lo recuperas.</li>
</ul>
<p class="tip">Comparte los enlaces de invitación solo con quien corresponda: quien tenga el enlace puede entrar en ese grupo.</p>"""),
],
}

M["nextstop360"] = {
"intro": "Cómo moverte en autobús, metro, tren o BiciPalma por Mallorca sin pasarte de parada y cómo compartir tu viaje con quien te espera.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Abre la app y repasa el recorrido de bienvenida (puedes saltarlo).</li>
<li>Cuando te lo pida, acepta dos permisos: <b>la ubicación</b>, para saber dónde estás, y <b>las notificaciones</b>, para los avisos.</li>
<li><b>Instálala</b> en el móvil (botón «Cómo instalarla»; mira «Instalar la app») para abrirla como una app más.</li>
</ol>"""),
("instalar", "Instalar la app", """
<p>Es gratis, tarda menos de un minuto y no hace falta ninguna tienda de apps. Instalada, se abre como una app más, funciona sin conexión y te llegan los avisos.</p>
<p><b>Android</b></p>
<ol class="howto">
<li>Abre <a href="https://nextstop360.appsis360.com/">nextstop360.appsis360.com</a> en <b>Chrome</b>.</li>
<li>Pulsa <b>Cómo instalarla</b> → <b>Instalar ahora</b>. Si no sale, toca el menú <b>⋮</b> y elige <b>Instalar app</b>.</li>
<li>Elige <b>Instalar app</b> y no «Añadir a pantalla de inicio»: así los enlaces de los viajes que te compartan pueden abrirse directamente en la app.</li>
</ol>
<p><b>iPhone</b></p>
<ol class="howto">
<li>Abre la dirección en <b>Safari</b>.</li>
<li>Toca <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.</li>
<li>Usa siempre la app desde el icono: en iPhone los avisos solo llegan a la app instalada (iOS 16.4 o posterior).</li>
</ol>
<p><b>Ordenador</b></p>
<ol class="howto">
<li>En <b>Chrome</b> o <b>Edge</b>, pulsa el icono de instalar de la barra de direcciones.</li>
</ol>
<p class="tip">Tienes estos pasos en la propia app: pulsa «Instalar» al pie de cualquier pantalla. Si la instalaste antes del 19 de diciembre de 2026 desde gerardpasan.github.io, desinstálala y vuelve a instalarla desde nextstop360.appsis360.com: para el móvil son dos apps distintas.</p>"""),
("ir", "Ir a un sitio", """
<ol class="howto">
<li>En «¿Dónde vamos hoy?», escribe <b>cualquier dirección</b> de Mallorca (por ejemplo, «Carrer d'Aragó 215»), un lugar, una parada o una estación, márcalo con <b>Elegir en el mapa</b> o toca uno de los destinos frecuentes (aeropuerto, hospitales, universidad…). Si la dirección no sale mientras escribes, pulsa <b>Intro</b> para buscarla con más detalle.</li>
<li>El punto de partida es <b>tu ubicación</b>; puedes cambiarlo.</li>
<li>La app te recomienda la mejor opción en EMT Palma, TIB, metro, tren o BiciPalma, con transbordos o un tramo en bici si así llegas antes, y te dice <b>en qué parada bajar</b>.</li>
<li>Activa el aviso y sube al autobús: te avisa <b>una parada antes</b> y suena una <b>alarma al llegar</b>.</li>
</ol>"""),
("transbordos", "Rutas con 2 transbordos", """
<ul>
<li>Normalmente la app te propone trayectos directos o con un transbordo.</li>
<li>Si marcas <b>Mostrar rutas con 2 transbordos</b>, encima de las opciones de viaje, también busca combinaciones con dos cambios de línea. Te las enseña cuando no hay otra opción o cuando llegas antes.</li>
<li>En cada transbordo te avisamos para bajar y te decimos a qué línea subir.</li>
<li>La app recuerda tu elección. Desmárcalo para volver a ver solo rutas directas o con un transbordo.</li>
</ul>"""),
("taxi", "Cuando no hay transporte cerca", """
<ul>
<li>Si cerca de donde estás no hay ninguna combinación de bus, metro o tren hasta tu destino, la app te propone ir en <b>taxi o coche</b> hasta la parada más práctica y seguir desde allí en transporte público.</li>
<li>Si tu destino queda lejos de cualquier parada (una cala, por ejemplo), te propone acabar en taxi o coche desde la última parada.</li>
<li>Si no hay transporte público posible, te enseña cuánto se tarda en taxi o coche y puedes abrir la ruta en Google Maps.</li>
<li>Durante el tramo en bus, metro o tren, el aviso de parada funciona como siempre. En el tramo en coche no hay paradas, así que no suena ninguna alarma.</li>
</ul>
<p class="tip">El tiempo en taxi o coche es una estimación por distancia: depende del tráfico.</p>"""),
("pasa", "¿Cuándo pasa el bus?", """
<ul>
<li>Cada opción de viaje te dice cuándo pasan los <b>próximos</b> buses, metros o trenes por tu parada y a qué hora llegas, contando la espera.</li>
<li>Las opciones se ordenan por la hora a la que llegas. Si una línea no pasa hasta dentro de horas (el metro en domingo, por ejemplo) y hay otras, no te la propone.</li>
<li>Al preparar el aviso verás las tres próximas salidas y el botón <b>Ver en tiempo real</b>: abre la app de la EMT, «Próximas salidas» de la web del TIB o la circulación en tiempo real de SFM. Debajo tienes el <b>número de parada</b> para buscarla allí.</li>
</ul>
<p class="tip">Las horas salen del horario oficial y no tienen en cuenta retrasos. Para saber si va con retraso, usa el botón de tiempo real.</p>"""),
("bici", "Combinar con la bici (BiciPalma)", """
<p>En Palma, la app también tiene en cuenta las estaciones de <b>BiciPalma</b>, y te propone la bici cuando así llegas antes.</p>
<ul>
<li><b>Bici + bus o metro:</b> vas en bici hasta una estación cerca de la parada y sigues en transporte, o al revés al final del trayecto. Solo te lo propone si ahorras al menos 3 minutos.</li>
<li><b>Todo el trayecto en bici:</b> sale si tarda como mucho 5 minutos más que la mejor opción. Si es más rápido, lo verás marcado como <b>Más rápido en bici</b>.</li>
<li>Solo te propone estaciones con <b>bicis libres</b> al salir y <b>anclajes libres</b> al llegar, según lo que hay en ese momento.</li>
<li>Al tocar <b>todo en bici</b> verás los pasos y dos botones para abrir en Google Maps el camino andando a la estación y la ruta en bici. En ese trayecto no suena ninguna alarma, porque no hay paradas.</li>
<li>Si la bici va antes o después del bus o del metro, el aviso de parada funciona como siempre.</li>
<li>Para no ver las opciones en bici, apaga el interruptor <b>Incluir BiciPalma en las rutas</b>, arriba de las opciones. Por ejemplo, en el móvil de un niño. La app lo recuerda.</li>
</ul>
<p class="tip">Necesitas estar dado de alta en BiciPalma: la bici se desbloquea con su app, no con NextStop360. El tiempo en bici es una estimación: cuenta más rápido el tramo por carril bici, pero no sigue cada calle ni tiene en cuenta las cuestas.</p>"""),
("tad", "Bus a demanda (TAD) de la EMT", """
<p>Algunas zonas de Palma sin autobús regular tienen <b>bus a demanda</b> de la EMT: TaD1, TaD2, TaD7, TaD8, TaD28, TaD29 y TaD31B.</p>
<ul>
<li>Escribe la zona en «¿A dónde vas?» (por ejemplo, Son Gual, Puntiró, Torre de n'Hug o Son Llinàs), o abre <b>Bus a demanda de la EMT</b> en la pantalla de inicio para ver las siete líneas.</li>
<li>Cada línea muestra si <b>hoy hay servicio</b> y hasta qué hora, el horario de la semana y un enlace a la web de la EMT para reservarlo.</li>
<li>Funciona con <b>reserva previa</b>: no tiene horario de paso fijo.</li>
<li>Toca <b>Ir hasta…</b> para planificar el trayecto hasta la parada donde la TAD enlaza con el resto de la red. Ese tramo sí lleva aviso de parada.</li>
</ul>
<p class="tip">La EMT no publica las paradas de las TAD, así que en el tramo en bus a demanda no hay aviso de parada. La app no sabe qué días son festivo: en las líneas que no funcionan esos días lo verás indicado.</p>"""),
("ya-voy", "¿Ya estás dentro?", """
<p>Si ya vas en el bus, el metro o el tren, toca <b>¿Ya estás dentro?</b> en la pantalla de inicio, elige tu línea y tu parada y la app solo te avisa al llegar. En el metro, sin GPS, sigue tu viaje con el horario.</p>"""),
("compartir", "Que sepan que llegas bien", """
<ul>
<li>Al activar el aviso, elige a quién avisar (de tu agenda o añadiéndolo a mano).</li>
<li>Les llega por WhatsApp un enlace para seguirte: ven tu posición en directo y cuánto te falta, y reciben una notificación cuando llegas.</li>
<li>Podéis escribiros durante el viaje.</li>
<li>Si te comparten un viaje a ti, ábrelo con «¿Te han compartido un viaje? Ábrelo aquí».</li>
</ul>"""),
("pantalla", "Con la pantalla apagada", """
<p>Una app web no puede seguir usando el GPS ni hacer sonar una alarma fuerte con el móvil bloqueado. Por eso, al activar un aviso:</p>
<ul>
<li>La app deja programadas en el servidor dos notificaciones según el horario: <b>«Prepárate para bajar»</b> una parada antes y <b>«¡Bájate ya!»</b> al llegar. Llegan aunque el móvil esté bloqueado, siempre que hayas aceptado las notificaciones.</li>
<li>Suenan como una notificación normal, no como la alarma de la app, y en silencio solo vibran. Como siguen el horario, si el bus va con retraso pueden adelantarse un poco.</li>
<li>Quien sigue tu viaje ve que tu móvil no envía la posición y la app le enseña dónde deberías ir según el horario. Si 5 minutos después de la hora prevista no has llegado, le llega un aviso.</li>
</ul>
<p class="tip">Para que suene la alarma fuerte y tu familia vea tu posición exacta, deja la app abierta con la pantalla encendida durante el viaje.</p>"""),
("casa", "Volver a casa", """
<ul>
<li>Busca tu casa como cualquier destino y pulsa <b>🏠 Guardar como mi casa</b>. Saldrá la primera en <b>Guardados</b>.</li>
<li>Por la tarde y por la noche, si abres la app lejos de casa, arriba aparece <b>Volver a casa</b> con la mejor opción. Tócalo y tendrás la ruta.</li>
<li>Solo aparece si ya has dejado que la app use tu ubicación. Tu casa se guarda solo en tu móvil y tu ubicación no se envía a ningún sitio.</li>
<li>Para cambiarla, guarda otra. Para quitarla, abre tu casa y pulsa <b>Es tu casa · Quitar</b>.</li>
</ul>"""),
("temporada", "Recordatorios de temporada", """
<ul>
<li>Al final de la pantalla de inicio puedes encender <b>Recordatorios de temporada</b>: unos pocos avisos al año para animarte a moverte en transporte público y en bici (Sant Sebastià, Día de la Tierra, la playa, la Semana de la Movilidad, la Navidad…).</li>
<li>Vienen apagados. Llegan a las 11 de la mañana, nunca más de uno por semana, y no te llegan si ya has usado la app esos días.</li>
<li>Para quitarlos, desmarca la casilla. Al apagarlos se borra tu suscripción del servidor.</li>
</ul>"""),
("consejos", "Consejos", """
<ul>
<li>Funciona mejor con la <b>pantalla encendida</b>; si se apaga, te avisa igualmente con una notificación (mira «Con la pantalla apagada»).</li>
<li>Los datos de paradas y líneas se actualizan cada semana.</li>
<li>Tu ubicación se usa en tu dispositivo para calcular la ruta y no se guarda. Solo si compartes un viaje se guarda temporalmente para quien lo sigue.</li>
</ul>"""),
("temporada", "Recordatorios de temporada", """
<p>Unos pocos avisos al año para animarte a moverte en transporte público y en bici: Sant Sebastià, la playa, la Semana de la Movilidad, la Navidad…</p>
<ul>
<li>Vienen <b>activados</b>, pero solo llegan si has permitido los avisos de NextStop360.</li>
<li>Nunca llegan de noche, y no te llegan si ya has usado la app esos días.</li>
<li>Para no recibirlos, desmarca <b>Recordatorios de temporada</b> al final de la pantalla de inicio. Puedes volver a marcarlo cuando quieras.</li>
</ul>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>No encuentra una dirección:</b> escríbela con calle y número y pulsa <b>Intro</b>. Si sigue sin salir, busca un lugar cercano o márcala con <b>Elegir en el mapa</b>. La búsqueda solo incluye Mallorca.</li>
<li><b>No salen opciones en bici:</b> la bici solo se propone en Palma, si hay una estación de BiciPalma a unos minutos andando del origen y del destino, y si así llegas antes. Comprueba también que el interruptor <b>Incluir BiciPalma en las rutas</b> esté encendido.</li>
<li><b>«Ahora no podemos ver las bicis libres»:</b> no se ha podido consultar cuántas bicis hay en este momento. Las opciones salen igual, pero comprueba las bicis en la app de BiciPalma antes de ir.</li>
<li><b>El enlace de un viaje compartido se abre en el navegador:</b> en Android, ve a Ajustes → Aplicaciones → NextStop360 → Abrir de forma predeterminada y activa los enlaces compatibles. En iPhone, copia el enlace y, en la app, toca «¿Te han compartido un viaje? Ábrelo aquí» → «Pegar el enlace copiado».</li>
<li><b>No llegan los avisos:</b> acepta las notificaciones cuando la app te lo pida y revisa que no estén desactivadas en los ajustes del móvil. En iPhone, solo llegan con la app instalada en la pantalla de inicio.</li>
</ul>"""),
("actualizaciones", "Actualizaciones", """
<ul>
<li>La app se actualiza sola cuando la abres con conexión. Al abrirla después de una actualización, te avisa de la versión nueva.</li>
<li>La versión que tienes aparece al pie de cualquier pantalla. La lista de cambios está en el <a href="https://github.com/gerardpasan/NextStop360#historial-de-versiones">historial de versiones</a>.</li>
<li>Las paradas, líneas y horarios de EMT Palma y TIB, los carriles bici y las estaciones de BiciPalma se actualizan cada semana.</li>
<li>Al actualizarse no pierdes tus viajes recientes, tus contactos ni los viajes que sigues, y los enlaces que ya enviaste siguen funcionando.</li>
</ul>"""),
],
}

M["secretgift360"] = {
"intro": "Cómo organizar un amigo invisible, jugar a Roba un regalo y compartir tu lista de deseos por WhatsApp.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Abre la app y pulsa <b>Instalar</b> si quieres tenerla en el móvil. Solo la necesita quien organiza.</li>
<li>La app se abre en la pantalla principal, con tres botones: <b>Amigo invisible</b>, <b>Roba un regalo</b> y <b>Lista de deseos</b>. Para un amigo invisible, elige el primero y sigue estos pasos.</li>
<li>Pulsa <b>+ Nuevo amigo invisible</b> y, en <b>Gente</b>, apunta a todos con su nombre y su móvil. Hacen falta al menos 3 personas.</li>
<li>En <b>Detalles</b> pon la temática, la fecha, el lugar, el presupuesto y las normas, y elige una de las tres paletas de color. Los participantes verán la misma al abrir su enlace.</li>
<li>En <b>Enviar</b> revisa el mensaje y pulsa <b>OK, sortear y enviar</b>.</li>
</ol>
<p class="tip">La primera vez verás un <b>recorrido</b> de 6 pasos. Para repetirlo, pulsa «Recorrido» al pie de la app. Al terminar puedes <b>probar con un ejemplo</b>: haces el sorteo completo y ves lo que recibirían los demás, sin enviar nada a nadie.</p>"""),
("instalar", "Instalar la app", """
<p>Es gratis, tarda menos de un minuto y no hace falta ninguna tienda de apps. Solo la necesita quien organiza.</p>
<p><b>Android</b></p>
<ol class="howto">
<li>Abre <a href="https://secretgift360.appsis360.com/">secretgift360.appsis360.com</a> en <b>Chrome</b>.</li>
<li>Pulsa <b>Instalar</b> en la cabecera. Si no sale el aviso, toca el menú <b>⋮</b> y elige <b>Instalar app</b> o <b>Añadir a pantalla de inicio</b>.</li>
</ol>
<p><b>iPhone</b></p>
<ol class="howto">
<li>Abre la dirección en <b>Safari</b>.</li>
<li>Toca <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.</li>
<li>Organiza siempre desde el icono: lo que hagas antes en Safari no pasa a la app.</li>
</ol>
<p><b>Ordenador</b></p>
<ol class="howto">
<li>En <b>Chrome</b> o <b>Edge</b>, pulsa el icono de instalar de la barra de direcciones.</li>
</ol>
<p class="tip">Tienes estos pasos en la propia app: pulsa «Instalar» al pie de cualquier pantalla.</p>"""),
("gente", "Añadir participantes", """
<ul>
<li><b>Elegir de mi agenda:</b> en Android con Chrome puedes marcar varios contactos a la vez.</li>
<li><b>Añadir varios de golpe:</b> pega una lista con una persona por línea («Ana 612 345 678») o carga un archivo de contactos .vcf. Es la forma rápida en iPhone.</li>
<li>Los móviles que no son españoles van con prefijo: +33, +44…</li>
<li><b>Yo también participo:</b> escribe ahí tu nombre para entrar en el sorteo. Verás tu resultado en la propia app. Si no te has apuntado, la app te lo recuerda antes de sortear.</li>
<li><b>Quién no puede tocarle a quién:</b> prohíbe parejas. Vale en los dos sentidos.</li>
</ul>"""),
("enviar", "Enviar el resultado", """
<ul>
<li><b>Uno a uno (recomendado):</b> la app abre el chat de cada persona con su mensaje. Al tocar el enlace, ve directamente a quién regala, sin poner nada. Cada enlace lleva solo el resultado de esa persona.</li>
<li><b>Un solo mensaje para el grupo:</b> lo envías una vez. Como el enlace es el mismo para todos, cada uno toca su nombre y pone las 4 últimas cifras de su móvil.</li>
<li>La app escribe los mensajes, pero el botón de enviar lo pulsas tú en WhatsApp.</li>
</ul>
<p class="tip">En un grupo todos ven los móviles de los demás, así que alguien con ganas podría abrir el resultado de otra persona. Si os preocupa, usad el envío uno a uno.</p>"""),
("votar", "Votar los regalos", """
<ol class="howto">
<li>Después del sorteo, entra en <b>Votar</b> y pulsa <b>Abrir la votación</b>. Puedes hacerlo días antes de la entrega.</li>
<li>Manda el enlace al grupo o enseña el QR. Nadie tiene que instalar nada.</li>
<li>Cada uno toca su nombre y apunta en secreto <b>qué ha regalado</b>. Puede cambiarlo cuantas veces quiera hasta que cierres.</li>
<li>Cuando estén todos, pulsa <b>Cerrar la participación</b>. Desde ese momento nadie puede entrar ni cambiar su regalo.</li>
<li>Pulsa <b>Empezar a votar</b>. Los regalos salen barajados y sin nombres, y cada cual pone nota del 1 al 10.</li>
<li>Al cerrar la votación nadie puede cambiar sus notas. Descubres el podio puesto a puesto y, al final, entregas el <b>Regalo de Oro</b> al mejor valorado y el <b>Premio Limón</b> al que menos.</li>
</ol>
<ul>
<li><b>Reabrir la participación:</b> puedes hacerlo en cualquier momento, y solo tú. La votación se para, cada uno corrige su regalo y las notas se conservan. Después del podio eliges si reabres solo los regalos o también las notas.</li>
<li><b>Alguien llega tarde:</b> con la participación cerrada, toca su nombre en tu pantalla para dejarle entrar solo a esa persona.</li>
<li><b>Tu propio regalo:</b> cuando salga, solo tu móvil te avisa. Puedes votar para disimular: no cuenta.</li>
<li><b>Quien quede último organiza el próximo.</b> En su móvil sale un botón para copiar el grupo; solo le falta añadir los teléfonos.</li>
<li><b>Alguien sin móvil:</b> déjale el tuyo desde «Alguien sin móvil» para que apunte su regalo.</li>
<li><b>Alguien ha cogido el nombre de otro:</b> toca ese nombre en tu pantalla para liberarlo.</li>
</ul>
<p class="tip">Ábrela y ciérrala desde el mismo móvil con el que hiciste el sorteo: es el que sabe a quién regalaba cada uno. Todo se borra del servidor a los 30 días.</p>"""),
("robar", "Roba un regalo", """
<p>Otra forma de jugar: todos traen un regalo sin saber para quién será, y la app sortea en qué orden elige cada uno.</p>
<ol class="howto">
<li>En el inicio, elige <b>Roba un regalo</b> y pulsa <b>+ Nueva partida</b>. Apunta los nombres; el móvil es opcional.</li>
<li>En <b>Invitar</b>, pulsa <b>OK, abrir la sala</b> y manda el enlace al grupo o enseña el QR. Cada uno lo abre y toca su nombre.</li>
<li>Cuando estéis todos juntos, entra en <b>Turnos</b> y pulsa <b>Sortear los turnos</b>. A cada uno le sale el suyo en su móvil a la vez, con la lista completa. Tú ves los turnos de todos, con una marca en quien no ha entrado, para decírselo de viva voz.</li>
</ol>
<ul>
<li>A partir de ahí jugáis vosotros: en su turno, cada uno coge un regalo del montón o le quita el suyo a otro. La app no lleva la cuenta de los robos.</li>
<li><b>Para que el turno salga solo</b>, hay que tener abierta la página del enlace. Si alguien la cerró, lo verá al volver a entrar. También puedes pulsar <b>Enviar los turnos al grupo</b>.</li>
<li><b>Alguien no ha venido:</b> toca su nombre antes de sortear y márcalo.</li>
<li><b>Repetir el sorteo:</b> borra los turnos y vuelve a la sala, sin que nadie tenga que entrar otra vez.</li>
</ul>"""),
("deseos", "Lista de deseos", """
<p>Apuntas lo que te gustaría recibir, lo mandas al grupo y cada uno reserva en secreto lo que te regala. Así nadie repite.</p>
<p><b>Si haces la lista</b></p>
<ol class="howto">
<li>En el inicio, elige <b>Lista de deseos</b> y pulsa <b>+ Nueva lista de deseos</b>. Pon tu nombre, el de la lista y el día de los regalos.</li>
<li>Añade tus deseos. Solo hace falta el nombre; también puedes poner una <b>foto</b>, el enlace a la tienda, la talla o el color, una nota y cuántos quieres. Con <b>Guardar y más deseos</b> apuntas otro sin salir; con <b>Guardar y ver mi lista</b>, terminas.</li>
<li>En <b>Compartir</b>, pulsa <b>Enviar al grupo de WhatsApp</b> o enseña el QR. Es un solo enlace para todos.</li>
<li>Cuando llegue el día, pulsa <b>Ya he abierto los regalos</b>: verás quién te regaló cada cosa y podrás dar las gracias. Después ya no se puede reservar ni cambiar la lista.</li>
</ol>
<p><b>Si regalas</b></p>
<ol class="howto">
<li>Abre el enlace y escribe tu nombre. No instalas nada.</li>
<li>Pulsa <b>Lo regalo yo</b>. Si quiere varios, eliges cuántos. Para algo caro, <b>Lo regalamos entre varios</b> abre un grupo al que se apuntan los demás. La app no maneja dinero.</li>
<li>Cuando lo tengas, pulsa <b>Ya lo he comprado</b>. En <b>Lo que regalo</b> ves lo tuyo, y puedes anularlo.</li>
</ol>
<ul>
<li><b>La sorpresa:</b> en tu móvil todos los deseos salen igual, estén reservados o no. Si quitas uno que estaba reservado, la app avisa a quien lo reservó, no a ti.</li>
<li><b>Lista de un niño:</b> al crearla, elige «Para un niño». Quien la lleva puede activar <b>Ver reservas</b> para coordinar a la familia.</li>
<li><b>De un año a otro:</b> las listas no se borran solas. Entra en una ya abierta y pulsa <b>Copiar para otro año</b>. Para borrarla, ve a <b>Detalles</b>.</li>
<li><b>Guardar mi acceso:</b> en <b>Detalles</b> tienes un enlace privado para llevar tu lista a otro móvil. No lo mandes al grupo: quien lo tenga puede cambiarla o borrarla.</li>
</ul>
<p class="tip">No abras el enlace del grupo en otro móvil o en otro navegador: ahí no sabe que la lista es tuya y se ven las reservas.</p>"""),
("historial", "Pantalla de inicio", """
<ul>
<li>La pantalla de inicio es la principal: tiene los tres botones y te dice cuántos tienes en marcha. Toca uno para entrar en su apartado, donde está todo lo tuyo. Para volver, usa el botón <b>‹</b> de arriba.</li>
<li><b>+ Nuevo amigo invisible:</b> empieza otro sin perder los que tengas abiertos. Puedes llevar varios a la vez.</li>
<li><b>Los que organizas</b> muestran en qué punto están: preparando, mensajes por enviar, votación abierta o terminado.</li>
<li><b>En los que participas</b> aparecen solos al abrir su enlace por primera vez. Si dos se llaman igual, pulsa <b>Cambiar nombre</b>: solo lo ves tú.</li>
<li><b>Compartir la app:</b> el botón de compartir, arriba, manda un mensaje por WhatsApp para que otra gente organice el suyo. No incluye nada de tus sorteos.</li>
<li><b>Copiar:</b> crea uno nuevo con la misma gente, los detalles y las parejas prohibidas. No se repiten las parejas de la vez anterior; puedes desactivarlo en Gente.</li>
<li><b>Colores:</b> toca la paleta, arriba, en cualquier pantalla. En tus sorteos cambian también los enlaces que envíes después; en los demás, solo tu dispositivo.</li>
<li>Una semana después de la fecha, o al acabar la votación, los que organizas pasan a <b>Terminados</b>.</li>
</ul>
<p class="tip">La lista vive en cada dispositivo. En iPhone, los enlaces de WhatsApp se abren en Safari, que no comparte datos con la app instalada: los sorteos en los que participas saldrán en Safari.</p>"""),
("participantes", "Qué ve quien participa", """
<ul>
<li>Recibe un WhatsApp con los detalles y un enlace. No instala nada ni se registra.</li>
<li>Con el mensaje individual, ve directamente a quién regala. Con el de grupo, toca antes su nombre y pone las 4 últimas cifras de su móvil.</li>
<li>Puede volver a mirarlo cuando quiera desde el mismo mensaje.</li>
<li>Si le gusta, desde ahí mismo puede organizar el suyo con otro grupo, instalar la app o recomendarla.</li>
</ul>"""),
("cambios", "Cambios después del sorteo", """
<ul>
<li>Al sortear, la lista queda cerrada. Solo tú puedes cambiarla: en Gente, pulsa <b>Reabrir la lista</b>. Eso anula el sorteo y hay que repetirlo. Si había una votación, se borra.</li>
<li><b>Cambiar la fecha, el lugar u otro detalle</b> no anula el sorteo: en Detalles, pulsa <b>Cambiar los detalles</b>. Después puedes avisar al grupo por WhatsApp.</li>
<li>Los enlaces que ya enviaste seguirán mostrando el resultado antiguo: avisa a todos y manda los nuevos.</li>
<li>Los datos están solo en tu dispositivo. Si borras los datos del navegador, se pierden.</li>
</ul>"""),
("temporada", "Recordatorios de temporada", """
<ul>
<li>Unos pocos avisos al año para organizar con tiempo el amigo invisible, la carta a los Reyes, San Valentín, Sant Jordi o el regalo del profe.</li>
<li>Vienen <b>activados</b>, pero solo llegan si has permitido los avisos de SecretGift360. La app te lo pregunta una vez, tras un sorteo o al crear una lista; también puedes pulsar <b>Permitir avisos</b> al final del inicio.</li>
<li>Llegan a las 11 de la mañana, nunca más de uno por semana, y no te llegan si ya has usado la app esos días.</li>
<li>Para quitarlos, desmarca <b>Recordatorios de temporada</b> al final de la pantalla de inicio. Tu suscripción se borra del servidor. Puedes volver a marcarlo cuando quieras.</li>
<li>En iPhone, solo llegan con la app instalada en la pantalla de inicio (iOS 16.4 o posterior).</li>
</ul>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>He perdido mi lista de deseos:</b> abre el enlace de «Guardar mi acceso». Sin él no se puede recuperar, porque no hay cuentas.</li>
<li><b>«Se te han adelantado»:</b> alguien lo ha reservado antes que tú. Elige otra cosa o apúntate si es a medias.</li>
<li><b>«Esas cifras no coinciden»:</b> el móvil que apuntaste no es el que usa esa persona. Mándale su mensaje uno a uno, que no pide cifras.</li>
<li><b>«Este móvil ya es de…»:</b> cada móvil recuerda el primero que abrió. Si dos personas comparten móvil, manda a la segunda su mensaje individual.</li>
<li><b>No aparece «Elegir de mi agenda»:</b> solo funciona en Android con Chrome. En los demás, pega la lista.</li>
<li><b>No sale ninguna combinación:</b> hay demasiadas parejas prohibidas para tan poca gente. Quita alguna.</li>
<li><b>En la votación, «Ese nombre ya ha entrado desde otro móvil»:</b> quien organiza puede liberarlo tocando ese nombre en su pantalla.</li>
<li><b>Cierras la app a media votación:</b> no se pierde nada. Quien organiza vuelve desde el inicio, y los demás con el mismo enlace.</li>
</ul>"""),
("versiones", "Actualizaciones", """
<p>La app se actualiza sola: no hay que descargar nada. Si sale «Hay una versión nueva», pulsa <b>Actualizar</b>. Tu grupo y los enlaces ya enviados siguen funcionando. La versión que usas aparece al pie.</p>"""),
],
}

M["paylist360"] = {
"intro": "Cómo controlar los pagos de eventos, torneos, fiestas, viajes de grupo o regalos: crear la lista, enviar los enlaces, confirmar pagos y cerrarla.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Abre la app y pulsa <b>+ Nuevo evento</b>. Pon el nombre, el día y tu nombre.</li>
<li>Escribe cuánto paga cada persona y hasta cuándo. Si quieres, divídelo en varios pagos y pon tu cuenta o tu Bizum.</li>
<li>Pulsa <b>Crear evento</b> y después <b>+ Añadir personas</b>.</li>
<li>Pulsa <b>Enviar los enlaces por WhatsApp</b>: cada persona recibe el suyo.</li>
<li>Cuando apunten sus pagos, revísalos en <b>Por confirmar</b>.</li>
</ol>
<ul>
<li><b>Ahora toca:</b> al abrir un evento, la app te dice qué hay que hacer en ese momento: revisar pagos, enviar enlaces o recordar un pago.</li>
<li><b>Más opciones:</b> ahí está todo lo demás: importes, gestión con otros, PDF y Excel, copiar, cerrar o borrar.</li>
<li><b>Ideas:</b> en el inicio verás un plan que cambia con la época del año. Pulsa <b>Organizarlo</b> y se abre un evento con el nombre puesto. Para ver más ideas, desliza la tarjeta con el dedo; también pasan solas.</li>
<li><b>Volver:</b> está siempre arriba a la izquierda. Si tienes cambios sin guardar, te avisa antes de salir.</li>
</ul>
<p class="tip">La primera vez verás un <b>recorrido</b> de 5 pasos. Para repetirlo, pulsa «Recorrido» al pie. También puedes <b>probar con un ejemplo</b>, que no envía nada a nadie.</p>
<p class="tip">La app no mueve dinero. Cada uno paga como siempre, por Bizum, transferencia o en efectivo, y la app lleva la cuenta.</p>"""),
("instalar", "Instalar la app", """
<p>Es gratis, tarda menos de un minuto y no hace falta ninguna tienda de apps. Solo la necesita quien organiza.</p>
<p><b>Android</b></p>
<ol class="howto">
<li>Abre <a href="https://paylist360.appsis360.com/">paylist360.appsis360.com</a> en <b>Chrome</b>.</li>
<li>Pulsa el botón amarillo de instalar, arriba. Si no sale, toca el menú <b>⋮</b> y elige <b>Instalar app</b> o <b>Añadir a pantalla de inicio</b>.</li>
</ol>
<p><b>iPhone</b></p>
<ol class="howto">
<li>Abre la dirección en <b>Safari</b>.</li>
<li>Toca <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.</li>
<li>Crea tus eventos desde el icono: lo que hagas antes en Safari no pasa a la app, salvo con una copia de seguridad.</li>
</ol>
<p><b>Ordenador</b></p>
<ol class="howto">
<li>En <b>Chrome</b> o <b>Edge</b>, pulsa el icono de instalar de la barra de direcciones. En Safari de Mac, <b>Archivo</b> → <b>Añadir al Dock</b>.</li>
</ol>
<p class="tip">Tienes estos pasos en la propia app: pulsa «Instalar» al pie de cualquier pantalla.</p>"""),
("gente", "Añadir personas", """
<ul>
<li>Escribe o pega la lista, con una persona por línea y el móvil si quieres: «Ana 612 345 678».</li>
<li><b>Elegir de mi agenda:</b> en Android con Chrome puedes marcar varios contactos a la vez.</li>
<li>El móvil es opcional y solo sirve para abrir directamente su chat de WhatsApp. Se queda en tu dispositivo; si compartes la gestión del evento, se guarda cifrado para que solo lo lean quienes lo gestionan contigo. Los que no son españoles van con prefijo: +33, +44…</li>
<li>Caben hasta 150 personas por evento.</li>
<li><b>Cambiar el nombre o el móvil:</b> toca a la persona en la lista y después toca su nombre o su móvil. El enlace que ya le enviaste sigue funcionando.</li>
<li><b>Quitar a varias a la vez:</b> en el evento, <b>Más opciones</b> → <b>Quitar personas</b>. Tócalas y confirma. También se borran sus pagos y justificantes, y no se puede deshacer.</li>
</ul>"""),
("importes", "Importes y plazos", """
<ul>
<li><b>Por defecto, todos pagan lo mismo:</b> la suma de los conceptos.</li>
<li><b>Plazos:</b> en <b>Más opciones</b> → <b>Cambiar importes y fechas</b>, elige en cuántos pagos se divide: 2, 3, 4… Se reparte a partes iguales y puedes cambiar cualquier importe. La app te dice cuánto falta o sobra. También puedes repartirlo en %. Si alguien paga un total distinto, se le ajusta el último pago.</li>
<li><b>Fecha del evento y fechas de pago:</b> la del evento es el día en que se celebra y sale en el enlace. Las de pago son las de cada plazo.</li>
<li><b>Tipos de persona:</b> para grupos que pagan otro importe, como acompañantes o entrenadores. Están en «Más detalles». Pones cuánto pagan de cada concepto.</li>
<li><b>Una persona concreta:</b> abre su ficha y pulsa <b>Cambiar</b>. Puedes ponerle un importe propio, por ejemplo un descuento por hermano. Con 0, no paga.</li>
</ul>"""),
("seguimiento", "Quién ha pagado", """
<ul>
<li><b>Al día</b> (verde): lo confirmado cubre lo que tocaba.</li>
<li><b>Por confirmar</b> (ámbar): lo ha apuntado, pero falta que lo revises.</li>
<li><b>Vencido</b> (rojo): ha pasado la fecha y falta dinero.</li>
<li><b>Pendiente</b> (gris): falta dinero, pero aún está en plazo.</li>
</ul>
<p>En la lista ves, en cada persona, una barra con lo que lleva y una etiqueta por pago: <b>✓</b> confirmado, <b>…</b> por confirmar y <b>✕</b> rechazado. Toca a la persona para ver todos sus pagos, justificantes y comentarios.</p>
<ul>
<li><b>Filtrar:</b> pulsa el botón que hay encima de la lista y elige: pendientes de pago, vencidos, por confirmar, al día, todo pagado y con comentarios.</li>
<li><b>Compartir esta lista:</b> con un filtro puesto, comparte o descarga solo a esas personas.</li>
</ul>
<p> Si alguien ya ha apuntado lo que debía, sale «Por confirmar» aunque haya pasado la fecha, y no se le reclama.</p>"""),
("confirmar", "Confirmar o rechazar pagos", """
<ol class="howto">
<li>Entra en <b>Por confirmar</b> y toca <b>Ver justificante</b>.</li>
<li>Comprueba en tu banco que el dinero ha llegado. Un justificante no demuestra por sí solo que se haya cobrado.</li>
<li>Pulsa <b>Confirmar</b>, o <b>Rechazar</b> y escribe el motivo. La persona lo verá en su enlace y podrá apuntarlo de nuevo.</li>
</ol>
<ul>
<li>¿Te has equivocado? Pulsa <b>Deshacer</b> en el aviso o, en la ficha de la persona, <b>Volver a «Por confirmar»</b>.</li>
<li><b>Marcar pagos:</b> si ya hay pagos hechos o te pagan en efectivo, pulsa <b>Marcar pagos</b> encima de la lista. Sale todo el mundo con sus plazos: toca los que estén pagados. También puedes tocar los plazos en la ficha de cada persona.</li>
<li><b>¿Te has equivocado?</b> Toca el plazo otra vez y se desmarca.</li>
<li><b>Ha pagado:</b> en la ficha de la persona, si quieres poner la forma de pago, la fecha u otra cantidad. Queda confirmado directamente y se puede quitar después.</li>
<li><b>Añadir el justificante:</b> al apuntar tú un pago, pulsa <b>Añadir justificante</b> y elige una foto o un PDF de hasta 5 MB. También puedes añadirlo después, en la ficha de la persona, a cualquier pago que no lo tenga. Ella también lo verá en su enlace.</li>
</ul>"""),
("notas", "Información y notas", """
<ul>
<li><b>Información para los participantes</b> (al crear el evento o en Cambiar importes y fechas, dentro de «Más detalles»): un texto breve sobre el evento. Sale en el enlace de cada persona, en el mensaje con el que se lo envías y en el PDF.</li>
<li><b>Cómo pagar</b> (al crear el evento o en Cambiar importes y fechas): tu cuenta, tu Bizum, a quién dar el efectivo o cualquier otra indicación. Sale en el enlace de cada persona, con un botón para copiarlo, y en los mensajes que envías. No sale en el PDF. Repasa bien el número de cuenta.</li>
<li><b>Nota de una persona:</b> abre su ficha y pulsa <b>Cambiar</b>. Por defecto solo la veis quienes gestionáis el evento. Si marcas <b>Que la vea en su enlace y salga en el PDF</b>, también la verá ella.</li>
<li><b>Nota de un pago:</b> se puede añadir al apuntarlo, tanto tú como el participante. La veis los dos.</li>
</ul>"""),
("avisos", "Avisos en tu móvil", """
<ul>
<li>Pulsa <b>Activar avisos</b> en el evento o en <b>Ayuda</b> y acepta el permiso. Te llegará un aviso cuando alguien apunte un pago o te conteste.</li>
<li><b>En iPhone,</b> instala antes la app en la pantalla de inicio y actívalos desde ahí. Hace falta iOS 16.4 o posterior.</li>
<li>Se activan en cada dispositivo por separado. Para quitarlos, <b>Ayuda</b> → <b>Desactivar avisos</b>.</li>
</ul>"""),
("contestaciones", "Si dicen que ya han pagado o que no pagan", """
<ul>
<li>Desde su enlace, cada persona puede decir <b>Ya lo he pagado antes</b> o <b>No voy a pagar</b>, siempre con un comentario.</li>
<li>Lo verás en <b>Por confirmar</b>, en la lista y en su ficha. Mientras no lo revises, no se le reclama.</li>
<li><b>Apuntar su pago:</b> si es verdad que pagó. <b>Aceptar: no paga:</b> pone su importe a 0 €. <b>Contestar:</b> le escribes una respuesta, que verá en su enlace.</li>
</ul>"""),
("compartir", "Compartir el estado de los pagos", """
<ol class="howto">
<li>En el evento, pulsa <b>Compartir</b>.</li>
<li>Elige <b>Con nombres</b>, para ver cómo va cada persona, o <b>Solo totales</b>, sin ningún nombre. Con nombres puedes sacar a todos o solo a los pendientes, los vencidos, los que faltan por confirmar o los que van al día.</li>
<li>Pulsa <b>Enviar PDF por WhatsApp</b> y elige WhatsApp y el chat en el menú de tu móvil. En el ordenador, el PDF se descarga y lo adjuntas tú.</li>
</ol>
<ul>
<li><b>Enviar solo un texto:</b> manda el resumen escrito, sin PDF.</li>
</ul>
<p class="tip">Con nombres, todo el que lo reciba verá lo que ha pagado y lo que debe cada persona. Para un grupo, valora enviar solo los totales.</p>"""),
("dispositivos", "Usar la app en varios dispositivos", """
<p>Ten los mismos eventos en el móvil, la tableta y el ordenador, sin cuentas ni contraseñas.</p>
<ol class="howto">
<li>En el dispositivo donde tienes tus eventos, abre <b>Ayuda</b> → <b>Usar en varios dispositivos</b> → <b>Añadir otro dispositivo</b>. Sale un código QR.</li>
<li>Con el otro móvil, abre la cámara, apunta al código y toca el enlace. Si no tiene cámara, abre PayList360 en él, entra en <b>Ayuda</b> → <b>Usar en varios dispositivos</b> y escribe el código.</li>
<li>Pulsa <b>Unir este dispositivo</b>. Tus eventos aparecen en los dos.</li>
</ol>
<ul>
<li><b>Todo se pasa solo:</b> eventos nuevos, pagos, teléfonos y plantillas. Con la app abierta, en menos de un minuto.</li>
<li><b>El código</b> vale una sola vez y 10 minutos. No se lo enseñes a nadie: quien lo use tendrá todos tus eventos.</li>
<li><b>¿Has perdido un dispositivo?</b> Desde otro, entra en <b>Mis dispositivos</b> y pulsa <b>Quitar</b>. Ya no podrá abrir tus eventos. Después guarda una copia de seguridad nueva, porque las anteriores dejan de servir. Si crees que alguien lo tiene desbloqueado, crea también enlaces nuevos para todos los participantes: en cada evento, <b>Más opciones</b> → <b>Gestionar con otros</b>.</li>
<li><b>Los avisos</b> se activan en cada dispositivo.</li>
<li><b>En iPhone,</b> si usas la app instalada, ábrela y escribe el código en <b>Ayuda</b>. Safari y la app guardan los datos por separado.</li>
<li>Puedes unir hasta 8 dispositivos.</li>
</ul>
<p class="tip">Es para tus propios dispositivos. Para que otra persona lleve un evento contigo, usa <b>Gestionar con otros</b>.</p>"""),
("compartida", "Gestionar el evento con otros", """
<p>Varias personas pueden llevar el mismo evento, cada una desde su dispositivo y sin crear cuentas.</p>
<ol class="howto">
<li>En el evento, pulsa <b>Más opciones</b> → <b>Gestionar con otros</b> y después <b>+ Invitar a alguien</b>.</li>
<li>Escribe su nombre y elige qué puede hacer.</li>
<li>Envíale la invitación en un chat privado, nunca en un grupo. Vale para un solo dispositivo y caduca en 7 días.</li>
<li>Esa persona abre el enlace y pulsa <b>Unirme</b>. El evento aparece en su app.</li>
</ol>
<ul>
<li><b>Solo ver:</b> ve la lista, los pagos y los justificantes. No cambia nada ni ve los móviles.</li>
<li><b>Ayudante:</b> confirma, rechaza y apunta pagos, contesta y reclama por WhatsApp.</li>
<li><b>Gestor:</b> todo lo anterior y, además, personas, importes, plazos y datos para el ingreso.</li>
<li><b>Solo quien organiza</b> puede cerrar, reabrir o borrar el evento e invitar a otros. Se puede compartir con 10 personas.</li>
</ul>
<ul>
<li><b>Cambios a la vez:</b> se juntan solos. Si dos personas cambian el mismo dato, queda el último que se envía. Con la app abierta, los cambios de los demás llegan en unos segundos.</li>
<li><b>Quién hizo qué:</b> cada pago dice quién lo confirmó, y en <b>Gestión compartida</b> está el historial.</li>
<li><b>Avisos:</b> cada persona los activa en su dispositivo.</li>
<li><b>Quitar el acceso:</b> en <b>Gestión compartida</b>, pulsa <b>Quitar acceso</b>. El evento desaparece de su app cuando la abra con conexión. Lo que ya haya visto o copiado, como los enlaces de los participantes, no se puede borrar. Si no te fías, crea enlaces nuevos en la ficha de cada persona.</li>
<li><b>En iPhone,</b> si usas la app instalada, copia el enlace, ábrela y pulsa <b>Me han invitado a gestionar un evento</b>.</li>
</ul>
<p class="tip">Invita solo a personas de confianza: verán los nombres, los pagos y los justificantes de todos.</p>
<p><b>Si dejas de fiarte de alguien:</b> quítale el acceso y después pulsa <b>Crear enlaces nuevos para todos</b>, en la misma pantalla. Los enlaces de antes dejan de funcionar y tendrás que enviar los nuevos. Los pagos se conservan.</p>
<p>Si activas los avisos, te llega uno cuando un gestor cambia los datos para el ingreso.</p>"""),
("viajes", "Viajes: antes y durante", """
<ul>
<li><b>Antes de salir,</b> usa PayList360 para reunir el dinero: hotel, autobús, inscripción…</li>
<li><b>Durante el viaje,</b> usa <a href="/apps/shoplist360/">ShopList360</a> para repartir lo que surja: gasolina, peajes, entradas… Se abre con la cesta de <b>Gastos de viaje</b> preparada: revísala, créala, invita al grupo y la app calcula quién paga a quién.</li>
<li>Si tu evento parece un viaje, la app te lo propone cuando se acerca la fecha y, con todo pagado, lo deja a mano hasta el viaje. También está en <b>Más opciones</b> → <b>Repartir gastos del viaje</b>.</li>
</ul>
<p class="tip">El enlace solo lleva el nombre y la fecha del evento, para dejar la cesta preparada. La lista de personas y los pagos no se comparten.</p>"""),
("reclamar", "Enviar enlaces y recordar pagos", """
<ul>
<li><b>Recordar el pago:</b> en la ficha de una persona o, para todos los que van con retraso, en <b>Ahora toca</b>. El mensaje ya lleva lo que falta, la fecha y su enlace, y puedes cambiarlo.</li>
<li>La app abre el chat de cada uno, de uno en uno. El botón de enviar lo pulsas tú en WhatsApp.</li>
<li><b>Si un enlace se ha reenviado a otra persona,</b> abre su ficha y pulsa <b>Más opciones</b> → <b>Anular el enlace y crear otro</b>. Después envíale el nuevo.</li>
</ul>"""),
("cerrar", "Cerrar la lista", """
<ul>
<li>Cuando esté todo pagado, la app te propone <b>Cerrar la lista</b>. También puedes cerrarla cuando lo consideres, en <b>Más opciones</b>, aunque falte alguien.</li>
<li>Con la lista cerrada, los participantes pueden ver sus pagos, pero no apuntar más. Tú puedes seguir confirmando los que estuvieran pendientes.</li>
<li>Los datos y justificantes se borran a los <b>90 días</b>. La fecha sale en el evento. Hasta entonces puedes pulsar <b>Reabrir la lista</b>.</li>
<li>Si no la cierras, se cierra sola 60 días después del evento.</li>
</ul>
<h3>Guardar como plantilla</h3>
<ul>
<li>En el evento, toca <b>Más opciones</b> → <b>Guardar como plantilla</b>. Se guardan en tu móvil la gente, sus móviles, los conceptos, los importes y los tipos de persona. No se guardan fechas, pagos ni justificantes.</li>
<li>La plantilla sigue en tu móvil aunque el evento se borre a los 90 días o lo quites del dispositivo.</li>
<li>Al crear un evento nuevo, elige la plantilla en <b>Empezar desde una plantilla</b>, pon las fechas y revisa los importes.</li>
<li>Las plantillas se quedan en tu dispositivo. Si unes varios en <b>Mis dispositivos</b>, se pasan cifradas.</li>
</ul>"""),
("exportar", "Exportar y copia de seguridad", """
<ul>
<li><b>Guardar en PDF o Excel</b> (en Más opciones): saca el listado, con los totales por persona y por concepto y todos los pagos. Tus notas privadas solo salen en el Excel.</li>
<li><b>Copiar evento</b> (en Más opciones): crea otro con la misma gente, conceptos y plazos, sin los pagos. Cambia las fechas y envía los enlaces nuevos.</li>
<li><b>Copia de seguridad</b> (en Ayuda): las claves de tus eventos están solo en tus dispositivos. Guarda la copia para recuperarlos en otro móvil o si borras los datos del navegador. Si compartes un evento, guarda una copia nueva después: la anterior no lleva la llave de los móviles cifrados.</li>
</ul>
<p class="tip">Quien tenga el archivo de la copia puede gestionar tus eventos. No lo compartas.</p>"""),
("participantes", "Si participas en un evento", """
<ol class="howto">
<li>Abre el enlace que te han enviado. Verás tu total, los plazos y lo que llevas pagado. No hace falta instalar nada.</li>
<li>Paga como siempre. Si quien organiza ha puesto sus datos, los tienes en <b>Cómo pagar</b>. Después pulsa <b>Ya he pagado</b>. Pon el importe, la fecha y cómo has pagado.</li>
<li>Añade el justificante: una foto o un PDF de hasta 5 MB. Puedes tapar tu número de cuenta.</li>
<li>El pago queda <b>Por confirmar</b> hasta que lo revisen. Vuelve al mismo enlace para ver cómo está.</li>
</ol>
<p>Si ya pagaste antes o no te toca pagar, pulsa <b>No me toca pagar, o ya pagué antes</b> y explícalo en el comentario. Verás ahí la respuesta.</p>
<p class="tip">El enlace es personal: quien lo tenga puede ver tus pagos. No lo reenvíes.</p>"""),
("datos", "Qué pasa con los datos", """
<ul>
<li>Los datos y justificantes solo se usan para llevar los pagos del evento. <b>Nunca con fines comerciales</b>, ni para publicidad, ni se ceden a nadie.</li>
<li>Appsis360 no se pone en contacto con los participantes.</li>
<li>En su enlace, cada participante ve solo lo suyo. Quien organiza puede compartir un resumen de la lista. Los justificantes los ven la persona que paga, quien organiza y las personas con las que comparte la gestión.</li>
<li>Se borran solos 90 días después de cerrar la lista. Quien organiza puede borrarlos antes con <b>Borrar evento</b>.</li>
<li>No se usan para hacer perfiles de nadie. Sin cuentas, sin anuncios y sin cookies de seguimiento.</li>
<li>Las plantillas que guardas se quedan en tu dispositivo. Si unes varios, se pasan cifradas.</li>
</ul>
<p>Más información en la <a href="/privacidad">política de privacidad</a>.</p>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>No reconoces a quien te pide el dinero:</b> los datos para el ingreso los escribe quien organiza, no PayList360. Si algo no te cuadra, pregúntale por teléfono antes de pagar.</li>
<li><b>«Este enlace ya no funciona»:</b> quien organiza ha creado otro, te ha quitado de la lista o los datos ya se han borrado. Pídele el actual.</li>
<li><b>El justificante no se ha subido:</b> el pago sí está apuntado. Pulsa <b>Añadir justificante</b> en tu pago.</li>
<li><b>Sin conexión:</b> quien organiza puede seguir trabajando. Los cambios se envían solos al recuperar la conexión. Para apuntar un pago desde un enlace sí hace falta conexión.</li>
<li><b>«Este evento se ha cambiado a la vez en dos sitios»:</b> sale pocas veces, cuando los cambios no se pueden juntar. Elige con qué versión te quedas.</li>
<li><b>«Esta invitación ya no vale» o «ya se ha usado»:</b> pide otra a quien organiza.</li>
<li><b>«Faltan los móviles y los enlaces»:</b> recupera una copia de seguridad más reciente o pide otra invitación.</li>
<li><b>No veo en el móvil lo que hice en el ordenador:</b> une los dos en <b>Ayuda</b> → <b>Usar en varios dispositivos</b>.</li>
<li><b>No aparecen mis eventos:</b> en iPhone, Safari y la app instalada guardan los datos por separado. Recupéralos con la copia de seguridad.</li>
</ul>"""),
("actualizaciones", "Actualizaciones", """
<ul>
<li>La app se actualiza sola. Cuando hay una versión nueva, te avisa y puedes ver las novedades.</li>
<li>Al actualizarse no pierdes tus eventos, y los enlaces que ya enviaste siguen funcionando.</li>
</ul>"""),
],
}

M["sporttext360"] = {
"intro": "Cómo saber qué deporte hay hoy, a qué hora y en qué plataforma verlo: buscar, ir por número de página, filtrar, guardar eventos y enviarlos por WhatsApp.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Abre <a href="https://sporttext360.appsis360.com/">sporttext360.appsis360.com</a>. La primera vez verás un <b>recorrido</b> de 5 pasos.</li>
<li>En el inicio tienes lo que está <b>en directo</b> y lo que empieza después, con la hora de tu país.</li>
<li>Toca un evento para ver <b>dónde verlo</b> y si es gratis o de pago.</li>
<li>Pulsa <b>Ver en…</b> para abrir la plataforma y busca allí el evento.</li>
</ol>
<p class="tip">SportText360 no emite nada: te dice qué hay y dónde, y te lleva a la plataforma. Para lo de pago necesitas estar abonado.</p>
<p class="tip">Para repetir el recorrido, pulsa «Recorrido» al pie de la app.</p>"""),
("instalar", "Instalar la app", """
<p>Es gratis, tarda menos de un minuto y no hace falta ninguna tienda de apps.</p>
<p><b>Android</b></p>
<ol class="howto">
<li>Abre <a href="https://sporttext360.appsis360.com/">sporttext360.appsis360.com</a> en <b>Chrome</b>.</li>
<li>Pulsa <b>Instalar</b>. Si no sale, toca el menú <b>⋮</b> y elige <b>Instalar app</b> o <b>Añadir a pantalla de inicio</b>.</li>
</ol>
<p><b>iPhone</b></p>
<ol class="howto">
<li>Abre la dirección en <b>Safari</b>.</li>
<li>Toca <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.</li>
</ol>
<p><b>Ordenador</b></p>
<ol class="howto">
<li>En <b>Chrome</b> o <b>Edge</b>, pulsa el icono de instalar de la barra de direcciones. En Safari de Mac, <b>Archivo</b> → <b>Añadir al Dock</b>.</li>
</ol>
<p class="tip">Tienes estos pasos en la propia app: pulsa «Instalar» al pie de cualquier pantalla.</p>"""),
("inicio", "El inicio: buscar y filtrar", """
<ul>
<li><b>Lo que no te puedes perder:</b> el recuadro con borde amarillo va pasando las finales y los grandes partidos que vienen. Toca uno para abrirlo, desliza para cambiar o páralo con el botón de pausa.</li>
<li><b>¿Qué quieres ver?</b> Escribe un equipo, una competición o un canal: «Barça», «Liga Endesa», «DAZN»… Al buscar se mira toda la semana y las grandes citas que ya tienen fecha. También puedes escribir un <b>número de página</b>.</li>
<li><b>Días:</b> la fila de días elige qué día ves. La rayita verde indica que ese día hay eventos.</li>
<li><b>Deportes:</b> toca un deporte para ver solo ese. Tus favoritos salen primero.</li>
<li><b>Gratis:</b> el primer botón de la fila de deportes. Deja solo lo que se ve en abierto o gratis en alguna plataforma.</li>
<li><b>Quitar:</b> borra todos los filtros de una vez.</li>
<li><b>Actualizar:</b> el botón de arriba descarga la última agenda publicada y te dice si ha cambiado algo.</li>
</ul>"""),
("numeros", "Ir por número de página", """
<p>Como en el teletexto, cada pantalla tiene su número. Lo ves arriba a la izquierda.</p>
<ol class="howto">
<li>En el inicio, escribe el número en <b>¿Qué quieres ver?</b> Por ejemplo, <b>301</b>.</li>
<li>Con la tercera cifra, la página se abre sola: en este caso, Fútbol.</li>
<li>Si solo recuerdas el principio, escribe una o dos cifras y elige en la lista.</li>
</ol>
<ul>
<li><b>100:</b> el inicio.</li>
<li><b>200:</b> todos los deportes.</li>
<li><b>301 a 372:</b> un número para cada deporte, siempre el mismo.</li>
<li><b>700:</b> cambiar de país.</li>
<li><b>801 en adelante:</b> los eventos del día que tengas elegido. El número sale debajo de la hora.</li>
</ul>
<p>¿No sabes el número? Pulsa <b>P Guía</b>, arriba en el inicio. Verás las páginas generales, tus favoritos y los deportes con eventos esta semana. Los 72 están en la tecla verde <b>Deportes</b>.</p>
<p class="tip">El número de un evento solo vale para ese día y puede cambiar si se corrige la agenda. Para mandárselo a alguien, usa <b>Compartir</b>.</p>"""),
("evento", "La ficha de cada evento", """
<ul>
<li>Ves la hora, cuánto falta o si está <b>en directo</b>, y la competición.</li>
<li><b>Dónde verlo:</b> cada plataforma con la etiqueta <b>GRATIS</b> o <b>DE PAGO</b> y su botón <b>Ver en…</b>, que abre su portada.</li>
<li><b>Canal por confirmar:</b> si no hemos encontrado una fuente fiable, la app lo dice en vez de inventárselo.</li>
<li><b>Mis eventos:</b> guarda el evento y elige con cuánta antelación te avisamos: 10 minutos, 30 minutos o 1 hora. Para que suene, actívalos en <b>¿Te aviso?</b>.</li>
</ul>"""),
("avisos", "Avisos en el móvil", """
<p>Los avisos llegan a la <b>app instalada</b>. En iPhone hace falta iOS 16.4 o posterior.</p>
<ol class="howto">
<li>Instala la app y ábrela desde su icono.</li>
<li>Arriba en el inicio, pulsa <b>¿Te aviso?</b> y después <b>Sí, avísame</b>.</li>
<li>Acepta el permiso. En un minuto te llegará uno de prueba.</li>
</ol>
<ul>
<li><b>Tus eventos:</b> toca la campana de un partido y te avisamos antes de que empiece. La antelación se elige en la ficha del evento y vale para todos.</li>
<li><b>Grandes citas:</b> finales y grandes partidos, uno al día como mucho, a las 10 de la mañana. Puedes recibir todas, solo las de tus deportes con estrella o ninguna.</li>
<li><b>Desactivarlos:</b> en el mismo panel, con <b>No me avises más</b>. Al hacerlo se borran tus datos de avisos.</li>
</ul>
<p class="tip">Si cambias de móvil, actívalos en el nuevo.</p>"""),
("deportes", "Todos los deportes y favoritos", """
<ul>
<li>La tecla verde <b>Deportes</b> abre los 72 deportes, ordenados por familias: balón, raqueta, motor, combate, agua, nieve…</li>
<li>Escribe el nombre o el número de página para ir directo. «Con eventos hoy» deja solo los que tienen algo hoy.</li>
<li>Toca la <b>estrella</b> para que ese deporte salga primero en el inicio.</li>
</ul>"""),
("pais", "Tu país y los horarios", """
<ul>
<li>La tecla amarilla <b>País</b> (página 700) cambia dónde lo ves: España, Argentina, México, Estados Unidos, Reino Unido o Japón.</li>
<li>Los horarios pasan a la hora de ese país. Los canales, de momento, son solo los de España.</li>
<li>El primer país sale de la zona horaria de tu móvil. No usamos tu ubicación.</li>
</ul>"""),
("compartir", "Compartir por WhatsApp", """
<ul>
<li>La tecla azul <b>Compartir</b> abre un mensaje ya escrito. Desde la ficha de un evento puedes elegir <b>Este evento</b> (con la hora, la competición, el canal y si es gratis) o <b>Toda la app</b>.</li>
<li>Pulsa <b>Enviar por WhatsApp</b>, usa el menú de compartir de tu móvil o cópialo para pegarlo donde quieras.</li>
<li>El enlace de un evento lo abre directamente en la app, aunque quien lo recibe no la tenga instalada.</li>
</ul>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>No sale un partido o ha cambiado la hora:</b> pulsa <b>Actualizar</b>, arriba en el inicio. La agenda se revisa cada mañana, y puede haber cambios de última hora. Al pie ves cuándo se revisó; si pone «Agenda antigua», confírmalo en la plataforma.</li>
<li><b>«No se ha podido cargar la agenda»:</b> revisa la conexión y pulsa <b>Probar otra vez</b>. Sin conexión verás la última agenda descargada.</li>
<li><b>El botón me lleva a la portada:</b> es así a propósito. Las plataformas no tienen enlaces fijos para cada partido; busca allí el evento.</li>
<li><b>«La página no existe» o «El evento ya ha terminado»:</b> abre <b>P Guía</b> para ver los números. Los de los eventos (801 en adelante) dependen del día que tengas elegido.</li>
<li><b>No me llegan los avisos:</b> abre la app desde su icono y mira que arriba ponga <b>Te aviso</b> sin interrogantes: significa que están activados. Revisa también los ajustes de notificaciones del móvil y que no tengas puesto «No molestar». Si una hora cambia a última hora, el aviso puede llegar tarde.</li>
<li><b>Los horarios no cuadran:</b> mira en <b>País</b> que esté elegido el tuyo.</li>
<li><b>¿Falta un deporte o un canal?</b> Propónlo en <a href="/ideas?app=sporttext360">Ideas</a>.</li>
</ul>"""),
("privacidad", "Tus datos", """
<p>Sin cuentas: tu país, tus deportes y tus eventos guardados se quedan en tu móvil. Solo si activas los avisos guardamos lo justo para enviártelos, sin nombre ni correo, y se borra al desactivarlos. Más detalles en la <a href="/privacidad#sporttext360">política de privacidad</a>.</p>"""),
("actualizaciones", "Actualizaciones", """
<p>La app se actualiza sola y te avisa cuando hay una versión nueva, con sus novedades. La agenda se renueva sin que tengas que hacer nada.</p>"""),
]}

M["sofaclub360"] = {
"intro": "Cómo apuntar las series y películas que queréis ver y las que ya habéis visto, compartir la lista con tu gente, poner notas, elegir qué ver esta noche y enseñar tu ranking.",
"sections": [
("empezar", "Primeros pasos", """
<ol class="howto">
<li>Abre <a href="https://sofaclub360.appsis360.com/">sofaclub360.appsis360.com</a>. La primera vez verás un <b>recorrido</b> de 5 pasos.</li>
<li>Escribe tu nombre o apodo y pulsa <b>Crear mi primera lista</b>. No hay cuentas ni contraseñas.</li>
<li>Pulsa <b>Añadir serie o película</b>, busca un título y elige dónde apuntarlo.</li>
<li>Pulsa <b>Invitar</b> y manda el enlace a tu gente.</li>
</ol>
<p class="tip">¿Quieres mirar antes? Pulsa <b>Probar con un ejemplo</b>: los títulos y las personas son inventados y nada sale de tu dispositivo.</p>
<p class="tip">Cada lista es un sofá, y cada persona tiene su cojín de color. Para repetir el recorrido, pulsa «Recorrido» al pie de la app.</p>"""),
("instalar", "Instalar la app", """
<p>Es gratis, tarda menos de un minuto y no hace falta ninguna tienda de apps.</p>
<p><b>Android</b></p>
<ol class="howto">
<li>Abre <a href="https://sofaclub360.appsis360.com/">sofaclub360.appsis360.com</a> en <b>Chrome</b>.</li>
<li>Toca el menú <b>⋮</b> y elige <b>Instalar aplicación</b> o <b>Añadir a pantalla de inicio</b>.</li>
</ol>
<p><b>iPhone</b></p>
<ol class="howto">
<li>Si ya tienes una lista, copia antes su enlace: <b>Invitar</b> → <b>Copiar</b>.</li>
<li>En <b>Safari</b>, toca <b>Compartir</b> y elige <b>Añadir a pantalla de inicio</b> → <b>Añadir</b>.</li>
<li>Abre la app desde su icono. Si está vacía, pega el enlace en <b>¿Ya tienes una lista?</b> y elige tu cojín.</li>
</ol>
<p><b>Ordenador</b></p>
<ol class="howto">
<li>En <b>Chrome</b> o <b>Edge</b>, pulsa el icono de instalar de la barra de direcciones.</li>
</ol>
<p class="tip">Tienes estos pasos en la propia app: pulsa «Instalar» al pie de cualquier pantalla.</p>"""),
("compartir", "Compartir la lista", """
<ul>
<li><b>Invitar:</b> manda el enlace por WhatsApp, cópialo o enseña el código QR para que lo escaneen. Quien lo abre escribe su nombre y pulsa <b>Sentarme en el sofá</b>.</li>
<li><b>En otro dispositivo tuyo:</b> abre el mismo enlace y elige tu cojín en <b>¿Ya estás en esta lista?</b></li>
<li><b>Varias listas:</b> toca la <b>casa</b>, arriba a la izquierda, para volver a la pantalla inicial. Ahí están todos tus sofás y puedes crear otro. También puedes tocar el nombre de la lista.</li>
<li><b>Ajustes:</b> en Invitar cambias el nombre de la lista, tu nombre y el color de tu cojín.</li>
<li><b>Cambiar el enlace:</b> si se ha escapado, el antiguo deja de funcionar. Tendrás que mandar el nuevo a todos.</li>
<li><b>Quitarla de este dispositivo:</b> la lista sigue para los demás. <b>Borrar la lista para todos</b> no se puede deshacer.</li>
</ul>
<p class="tip">Quien tiene el enlace puede ver, cambiar y borrar la lista. Mándalo solo a tu gente.</p>"""),
("anadir", "Buscar y añadir", """
<ol class="howto">
<li>Pulsa <b>Añadir serie o película</b>, escribe el título y pulsa <b>Buscar</b>. Sin título también puedes: toca el botón de filtros.</li>
<li>Pulsa <b>Añadir</b>. Si quieres, apunta quién la recomendó.</li>
<li>Elige <b>Pendiente</b>, <b>La estoy viendo</b> o <b>Ya la he visto</b>. Sigues en la misma pantalla, para añadir más.</li>
</ol>
<p><b>Dónde se ve:</b> debajo de cada título salen las plataformas de España, también las gratuitas. Si pone «Solo alquiler o compra», no está en ninguna suscripción. Lo verás en la búsqueda, en Descubrir y en tus listas, menos en Vista. Los datos son de JustWatch y pueden tardar unos días en cambiar.</p>
<p>Si no aparece, prueba con el título original o pulsa <b>apúntala a mano</b>. Para cambiarla de sitio, abre su ficha y toca otro estado: cambia para toda la lista.</p>"""),
("filtros", "Filtros y edad recomendada", """
<p>El botón de las tres rayas está en tu lista, en la búsqueda, en <b>Descubrir</b> y en <b>¿Qué vemos esta noche?</b> El número amarillo dice cuántos filtros hay puestos.</p>
<ul>
<li><b>En todas partes:</b> series o películas, temática, edad y país.</li>
<li><b>Actor o actriz:</b> en tu lista y en la búsqueda. Si hay varias personas con ese nombre, sale la más conocida.</li>
<li><b>Plataforma:</b> en tu lista y en <b>¿Qué vemos esta noche?</b></li>
<li><b>Solo lo de una persona:</b> toca su cojín en el sofá y su lista sale justo debajo: lo que añadió o recomendó, lo que está viendo y lo que ha visto. Con <b>Ver todo</b>, o tocándolo otra vez, vuelve entera.</li>
</ul>
<p><b>Edad recomendada:</b> sale en cada título, como <b>+7</b> o <b>+12</b>. Es la oficial de España o, si falta, la de Alemania. Los títulos sin edad no aparecen al filtrar por ella.</p>
<p class="tip">Terror, romance y música solo filtran películas, porque TMDB no clasifica así las series.</p>"""),
("opinar", "Notas y comentarios", """
<ul>
<li>Abre la ficha y pulsa <b>La he visto</b>, o <b>Valorar la serie</b>. Pon de 1 a 5 estrellas y, si quieres, la fecha, dónde la viste y un comentario.</li>
<li>Marca <b>Pasarla a Vista</b> cuando ya la hayáis visto todos.</li>
<li>La <b>media del sofá</b> se calcula con las notas de todos. En la lista sale con una estrella y el número de votos.</li>
<li><b>Cambiar mi opinión</b> la corrige, y dentro tienes <b>Borrar mi opinión</b>.</li>
</ul>"""),
("series", "Series y capítulos", """
<ul>
<li>Elige la temporada y toca los capítulos que has visto. También puedes pulsar <b>He visto el capítulo…</b> para marcar el siguiente o <b>He visto toda la temporada</b>.</li>
<li><b>Por dónde va cada uno</b> enseña el último capítulo de cada persona.</li>
<li>Al marcar el primero, la serie pasa sola a <b>Viendo</b>.</li>
<li>Si sale una temporada de una serie que llevabas al día, lo verás en <b>Viendo</b>.</li>
</ul>"""),
("noche", "¿Qué vemos esta noche?", """
<ol class="howto">
<li>En <b>Pendiente</b>, toca el botón azul <b>¿Qué vemos esta noche?</b></li>
<li>Di quién está en el sofá. La app descarta lo que ya ha visto alguno.</li>
<li>Elige película o serie y si tiene que durar menos de 2 horas. Con el botón de filtros añades temática, edad, país o plataforma.</li>
<li>Pulsa <b>La vemos</b> o <b>Propón otra</b>. En la propuesta ves la edad recomendada y las plataformas.</li>
</ol>
<p class="tip">¿Hay niños? Filtra por edad: solo propondrá títulos con una edad conocida y que no la pasen.</p>"""),
("descubrir", "Descubrir algo nuevo", """
<p>En <b>Pendiente</b>, toca <b>Descubrir algo nuevo</b>. Hay tres apartados:</p>
<ul>
<li><b>Para ti:</b> títulos parecidos a los que has puntuado con 4 o 5 y a las series que sigues, con el motivo de cada uno. Cuantas más notas pongas, mejor acierta. Con <b>No me interesa</b> no vuelve a salir.</li>
<li><b>Novedades:</b> lo que hay en los cines de España, lo reciente en plataformas y lo mejor valorado por el público de TMDB en los dos últimos años.</li>
<li><b>Premios:</b> las series y películas premiadas en los últimos Goya, Óscar y Emmy.</li>
</ul>
<p>Con <b>Añadir</b> eliges dónde va: Pendiente, Viendo o Vista.</p>"""),
("ranking", "Rankings", """
<p><b>Mis notas</b> reúne lo que has valorado en todas tus listas, de mejor a peor. Lo abres desde <b>Vista</b> o desde <b>Mis listas</b>. Con la misma nota, va primero lo último que viste.</p>
<ol class="howto">
<li>Pulsa <b>Compartir mi ranking</b>.</li>
<li>Elige si incluyes tus comentarios y de qué listas sale.</li>
<li>Pulsa <b>Crear el enlace</b> y envíalo.</li>
</ol>
<p>Quien lo abre solo puede mirar: no ve tus listas ni lo que opinan los demás. Con <b>Quiero verla</b> se guarda un título en su propia lista. Se actualiza solo, y con <b>Dejar de compartir</b> el enlace deja de funcionar.</p>
<p><b>El sofá</b> dice quién ha visto más en la lista que tienes abierta. Sale cuando sois dos o más.</p>
<ul>
<li><b>10 puntos</b> por cada película vista.</li>
<li><b>3 puntos</b> por cada capítulo. Una serie marcada como vista sin capítulos vale 10.</li>
<li><b>5 puntos más</b> por cada nota que pones.</li>
</ul>
<p class="tip">Toca a alguien del ranking para ver lo que ha visto. Este ranking solo lo ve quien está en la lista: no sale en el enlace de tu ranking.</p>"""),
("avisos", "Avisos en el móvil", """
<p>Están apagados hasta que tú los enciendas, y nunca llega más de uno al día.</p>
<ol class="howto">
<li>Pulsa <b>Avisos</b>, al pie de la app.</li>
<li>Deja marcados los que quieras: <b>Temporadas nuevas</b> de las series que sigues, <b>La propuesta del viernes</b> y <b>Ocasiones especiales</b>, unas seis al año.</li>
<li>Pulsa <b>Encender los avisos</b> y acepta el permiso. Te llegará uno de bienvenida.</li>
</ol>
<p>Se encienden en cada dispositivo por separado. Para quitarlos, entra en el mismo sitio y pulsa <b>Apagar los avisos</b>.</p>
<p class="tip">En el iPhone hay que instalar antes la app. La propuesta del viernes solo llega si has abierto la app en los últimos días y has puesto alguna nota.</p>"""),
("colores", "Colores y compartir la app", """
<ul>
<li><b>Colores:</b> toca la paleta de la cabecera y elige entre Terciopelo, Bosque, Mar y Noche, que es oscura. Se guarda en ese dispositivo.</li>
<li><b>Compartir la app:</b> el botón de la cabecera enseña un código QR y la manda por WhatsApp. Sirve para recomendarla: no da acceso a tus listas.</li>
</ul>"""),
("problemas", "Si algo no va bien", """
<ul>
<li><b>«Sin conexión»:</b> puedes seguir. Tus cambios se envían al volver la conexión.</li>
<li><b>«Este enlace ya no funciona»:</b> alguien ha cambiado el enlace o ha borrado la lista. Pide el nuevo y pégalo en esa pantalla.</li>
<li><b>He abierto la app y está vacía:</b> las listas se recuerdan en cada dispositivo. Pega el enlace de la tuya y elige tu cojín.</li>
<li><b>He perdido el enlace:</b> pídeselo a alguien de la lista. Si solo estabas tú y no la tienes en ningún dispositivo, no se puede recuperar.</li>
<li><b>No me llegan los avisos:</b> entra en <b>Avisos</b> y mira que ponga «Encendidos en este dispositivo». Revisa también que el móvil permita las notificaciones de SofaClub360 y que no esté en «No molestar».</li>
<li><b>La búsqueda no responde:</b> espera un momento o apunta el título a mano.</li>
<li><b>No ha desaparecido lo que he borrado en otro móvil:</b> abre la lista con conexión y se pondrá al día en unos segundos.</li>
<li><b>¿Echas algo de menos?</b> Propónlo en <a href="/ideas?app=sofaclub360">Ideas</a>.</li>
</ul>"""),
("privacidad", "Tus datos", """
<p>Sin cuentas ni anuncios. La lista se guarda en nuestro servidor para que la vea quien tiene el enlace, y se borra si nadie la abre en 18 meses. Más detalles en la <a href="/privacidad#sofaclub360">política de privacidad</a>.</p>
<p>SofaClub360 usa la API de TMDB, pero TMDB no la respalda ni la certifica. Los datos de plataformas son de JustWatch.</p>"""),
("actualizaciones", "Actualizaciones", """
<p>La app se actualiza sola y te avisa cuando hay una versión nueva, con sus novedades. Tus listas no se pierden.</p>"""),
]}
