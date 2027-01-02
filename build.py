#!/usr/bin/env python3
"""Genera la web de Appsis360 a partir de apps.json.

Uso:  python3 build.py
Para añadir una app: añádela en apps.json, pon su icono en img/<slug>.png y vuelve a ejecutar.
Los datos del titular (aviso legal) están en TITULAR, más abajo.
"""
import json, html, os
from manuals import M as MANUALES
from contenido import TEMAS, BLOG, CATS
from datetime import date

DOMINIO = "https://appsis360.com"
INSTAGRAM = "https://www.instagram.com/appsis360/"
FACEBOOK = "https://www.facebook.com/share/1ET7hEBHJp/"
EMAIL = "soporte@appsis360.com"
# Datos del titular. Añade "nif" y "domicilio" cuando los tengas (la LSSI los exige).
TITULAR = {
    "nombre": "Gerard Pasan Mora",
    "nif": "43076405G",
    "domicilio": "España",
}

# Cómo trata los datos cada app (resumen para la política de privacidad).
DATOS = {
    "statbench360": "Los partidos, la plantilla y el histórico se guardan solo en tu dispositivo. Si activas el modo online de un equipo, esos datos se guardan en un servidor de Supabase en la Unión Europea para compartirlos con tu cuerpo técnico.",
    "cupplan360": "Lo que preparas como entrenador (plantilla, planes de minutos y estadísticas) se guarda solo en tu dispositivo. Si organizas un torneo online, los datos del torneo se guardan en Supabase, en la Unión Europea: categorías, equipos, plantillas con el nombre y el dorsal de cada jugador, partidos, alineaciones, actas y el nombre de los anotadores y de los organizadores invitados. También se guarda un registro de cambios con la fecha y quién los hizo, que solo ven los organizadores y se borra con el torneo; de los jugadores solo recoge el dorsal. Si activas los avisos en el móvil, se guarda la dirección de envío que crea tu navegador, qué avisos quieres y, si eres familia, de qué equipos; no se guarda tu nombre ni tu teléfono. Los avisos viajan cifrados por el servicio de tu navegador o móvil (Google, Apple, Mozilla o Microsoft), no llevan nombres de jugadores y dejan de guardarse al desactivarlos o al borrarse el torneo. Cada organizador, cada equipo y cada anotador entran con su propio código, que se guarda como huella; los códigos que reparte el organizador se guardan además en los datos de su torneo para que pueda volver a enviarlos. El enlace público muestra a cualquiera que lo tenga el calendario, los resultados, la clasificación y los goles, tarjetas y MVP con el nombre y el dorsal del jugador. El organizador puede ocultar los nombres y dejar solo el dorsal. Las incidencias de un partido solo las ven el organizador y el anotador de ese partido. Para frenar abusos se guarda una huella temporal de la conexión, con una clave aleatoria que cambia cada día, nunca la dirección IP. Al importar listados desde Excel solo se leen el dorsal, el nombre y el club: no se piden DNI, fechas de nacimiento, teléfonos ni direcciones. Un torneo se borra del servidor cuando pasa 12 meses sin ningún cambio; antes, el organizador puede exportarlo o pedir que se borre.",
    "pitchplan360": "Los equipos, horarios y semanas se guardan en tu dispositivo, y los PDF y los mensajes de WhatsApp los generas y envías tú. Si creas un club online, se guardan en Supabase, en la Unión Europea, el plan del club, sus copias de seguridad, las peticiones de los entrenadores con su respuesta y el nombre de cada persona con clave de acceso. Solo los ve quien tiene una clave de ese club. Si activas los avisos, se guarda la suscripción de notificaciones de tu navegador para avisarte de peticiones y cambios del club. Si nadie abre el club en 18 meses, se borra del servidor con todo lo que contiene.",
    "time360": "Los proyectos, las horas y las propuestas se guardan en tu dispositivo. Si activas la sincronización, se guardan también en tu cuenta de Supabase para tenerlos en varios ordenadores.",
    "shoplist360": "Las listas y cestas compartidas se guardan en Supabase para que los miembros de tu grupo las vean. Mientras el grupo se use, se conservan todas sus cestas, también las antiguas; si pasa 18 meses sin ningún cambio, se borra del servidor. Si activas los avisos, se guarda la suscripción de notificaciones de tu navegador. Los recordatorios de temporada vienen activados y solo llegan si has permitido los avisos de la app; para ellos se guarda que los quieres, el día en que usaste la app por última vez (para no avisarte si ya la estás usando) y la zona que hayas elegido en Recetas para los platos típicos (solo la zona, nunca tu ubicación); se apagan desde Grupos → Avisos en el móvil.",
    "nextstop360": "Tu ubicación se usa en tu dispositivo para calcular la ruta, avisarte en tu parada y proponerte la vuelta a casa; no se guarda ni se envía. Si guardas tu casa, se queda solo en tu móvil. Si compartes un viaje en directo, la información del viaje se guarda temporalmente en Supabase para que quien lo sigue pueda verlo. Para mostrar las bicis libres de BiciPalma, la app pide la lista de estaciones al servicio público CityBikes desde tu móvil; no le envía tu ubicación ni tu destino. Si buscas una dirección, el texto que escribes se envía desde tu móvil a Photon y Nominatim, buscadores de OpenStreetMap, para encontrarla; no se les envía tu ubicación y NextStop360 no lo guarda. Para mostrar el tiempo en la portada, la app consulta Open-Meteo con una posición aproximada (redondeada a unos 10 km) o, si no la tiene, la de Palma. Los recordatorios de temporada vienen activados y solo llegan si has permitido los avisos de la app. Mientras estén activados se guarda la suscripción de notificaciones de tu navegador y el último día en que usaste la app, para no avisarte si ya la estás usando; puedes apagarlos al final de la pantalla de inicio y entonces se borran.",
    "secretgift360": "Los nombres, los móviles y el sorteo se guardan solo en el dispositivo de quien organiza. El enlace que envías por WhatsApp lleva dentro, codificados, el nombre del sorteo, los nombres, el resultado y una comprobación de las 4 últimas cifras de cada móvil. El sorteo no pasa por ningún servidor. Al abrir un enlace, el móvil lo recuerda en la pantalla de inicio, sin enviarlo a ningún sitio. Si quien organiza abre la votación, los nombres, el regalo que apunta cada uno, las notas y, al llegar al podio, la clasificación se guardan en Supabase, sin teléfonos, y se borran a los 30 días. En la modalidad «Roba un regalo» se guardan allí los nombres y el orden de los turnos, también sin teléfonos y con borrado a los 30 días. Las listas de deseos se guardan en Supabase para que otros puedan reservar: el nombre de quien la hace, el nombre y la fecha de la lista, los deseos con sus notas, enlaces y fotos, y el nombre de quien reserva cada cosa. Las fotos se reducen en el móvil antes de subirse, sin la ubicación. La ve cualquiera que tenga el enlace. A quien hizo la lista no se le envían las reservas hasta que indica que ha abierto los regalos, salvo en la lista de un niño, si activa «Ver reservas». Estas listas no se borran solas: se conservan para poder consultarlas otros años, hasta que quien la hizo la borra desde la app. Quien ha reservado puede anular su reserva hasta entonces. Para evitar abusos se guarda durante un día una huella de la conexión, sin la dirección IP. Los recordatorios de temporada vienen activados y solo llegan si has permitido los avisos de la app. Mientras estén activados se guarda la suscripción de notificaciones de tu navegador y el último día en que usaste la app, para no avisarte si ya la estás usando; puedes quitarlos al final de la pantalla de inicio y entonces se borran.",
    "sporttext360": "No tiene cuentas. Si no activas los avisos, no guarda nada tuyo en un servidor, aparte del contador de uso común a todas las apps: tu país, tus deportes favoritos, los eventos que guardas y la antelación elegida se quedan solo en tu dispositivo. Si activas los avisos, guardamos en nuestro servidor la dirección técnica de avisos de tu móvil, el país elegido, los deportes si pides solo tus favoritos, los eventos marcados y qué avisos se te han enviado, sin nombre ni correo. Se borran al desactivarlos o tras seis meses sin abrir la app, y los avisos llegan a través del servicio de Apple, Google, Mozilla o Microsoft. Para evitar abusos se guarda hasta el día siguiente una huella de la conexión, nunca la IP. El primer país se deduce de la zona horaria del móvil: no se pide tu ubicación. La app descarga la agenda de su propia web, sin enviar nada. Los botones de las plataformas abren su web, y a partir de ahí se aplica la privacidad de cada plataforma. Al enviar un evento por WhatsApp, el texto lo mandas tú desde tu móvil.",
    "paylist360": "El evento, los nombres, los importes, los datos para el ingreso que ponga quien organiza, los pagos y los justificantes se guardan en Supabase, en un espacio privado, para que cada participante vea lo suyo y quien organiza lo gestione. Los móviles se quedan en el dispositivo de quien organiza. Si comparte la gestión del evento con otras personas, los móviles y los enlaces personales se guardan cifrados: la llave va en la invitación y no llega a nuestro servidor, así que solo pueden leerlos las personas invitadas a gestionar. De ellas se guardan el nombre que ponga quien organiza y un historial de lo que hacen en el evento. Si una persona une varios dispositivos suyos, la lista de sus eventos y sus plantillas se guarda también cifrada, con una llave que no llega a nuestro servidor, junto con el nombre que ponga a cada dispositivo y la última vez que se usó; se borra al dejar de usarlo o tras 12 meses sin abrirse. Cada participante entra con un enlace personal y ve solo sus datos; quien organiza puede compartir un resumen del estado de los pagos, con nombres o solo con totales. Los justificantes, que puede subir el participante o quien gestiona el evento, los ven únicamente la persona que paga, quien organiza y las personas con las que comparte la gestión. No se usan con fines comerciales ni de publicidad, no se ceden a nadie y Appsis360 no contacta con los participantes. Si quien gestiona el evento activa los avisos, se guarda la suscripción de notificaciones de su navegador hasta que los desactiva, deja de gestionarlo o se borra el evento. Las fotos se reducen en el móvil antes de subirse, sin la ubicación. Todo se borra 90 días después de cerrar la lista; si no se cierra, se cierra sola 60 días después del evento. Quien organiza puede borrarlo antes. Para evitar abusos se guarda durante un día una huella de la conexión, sin la dirección IP.",
    "sofaclub360": "Las listas se guardan en Supabase para que las vean quienes tienen su enlace: los nombres o apodos que pongáis, los títulos, las notas, los comentarios, las fechas, dónde visteis cada cosa y los capítulos vistos. Del enlace solo se guarda la huella de su clave. Quien tiene el enlace puede ver, cambiar y borrar la lista. Si compartes tu ranking, quien tenga ese otro enlace ve tu nombre, tus notas y, si lo eliges, tus comentarios, hasta que dejes de compartirlo. Si nadie abre una lista en 18 meses, se borra del servidor; también puedes borrarla tú en cualquier momento. Para evitar abusos se cuenta el uso de cada conexión con una huella que cambia cada día y se borra en unos dos días; no se guarda la dirección IP. Lo que buscas se consulta en TMDB (The Movie Database) desde nuestro servidor, sin decirle quién eres, y se guarda 7 días para no repetir la consulta. Los carteles los descarga tu dispositivo directamente de TMDB, que ve tu dirección IP como cualquier web. Las propuestas de «Para ti» se calculan en tu dispositivo: al servidor y a TMDB solo se les piden títulos parecidos a otros, sin tus notas ni tu nombre. Si enciendes los avisos, guardamos la dirección técnica de avisos de tu dispositivo, qué avisos quieres, qué series sigues, el título que se te propone esa semana y qué avisos se te han enviado, sin tu nombre, tus notas ni tus comentarios. Llegan a través del servicio de Google, Apple, Mozilla o Microsoft, y todo se borra al apagarlos o tras seis meses sin abrir la app. Tus colores y lo que marcas como «No me interesa» se quedan en tu dispositivo. El ejemplo de prueba no sale de tu dispositivo.",
}

apps = json.load(open("apps.json", encoding="utf-8"))
e = html.escape
YEAR = date.today().year


def page(title, desc, body, depth=0, current="", path="", ld=None, image="img/og.png"):
    up = "../" * depth
    nav = [("Apps", "/#apps", "apps"), ("Blog", "/blog/", "blog"), ("Ideas", "/ideas", "ideas"),
           ("Soporte", "/soporte", "soporte"), ("Privacidad", "/privacidad", "privacidad")]
    navh = "".join(
        f'<a href="{h}"{" aria-current=page" if k == current else ""}{" class=hide-sm" if k in ("privacidad", "ideas") else ""}>{t}</a>'
        for t, h, k in nav)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMINIO}/{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{DOMINIO}/{path}">
<meta property="og:image" content="{DOMINIO}/{image}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Appsis360">
<meta name="twitter:card" content="summary_large_image">
{'<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' if ld else ''}
<link rel="alternate" type="application/rss+xml" title="Blog de Appsis360" href="{DOMINIO}/blog/feed.xml">
<meta name="theme-color" content="#07080A">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon-v2.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{up}styles.css">
<script src="/js/uso360.js" data-app="appsis360-web" defer></script>
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="{up}img/logo.svg" alt="">Appsis360</a>
  <nav class="nav" aria-label="Principal">{navh}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div><a class="brand" href="/"><img src="{up}img/logo.svg" alt="" width="28" height="28">Appsis360</a>
  <p style="margin:10px 0 0">© {YEAR} Appsis360 · Apps sencillas que resuelven cosas reales.</p>
  <p style="margin:8px 0 0">Síguenos: <a href="{INSTAGRAM}" rel="me noopener" target="_blank">Instagram @appsis360</a> · <a href="{FACEBOOK}" rel="me noopener" target="_blank">Facebook</a></p></div>
  <nav aria-label="Legal">
    <a href="/blog/">Blog</a><a href="/futbol-base/">Fútbol base</a><a href="/regalos-y-eventos/">Regalos y eventos</a><a href="/series-y-peliculas/">Series y pelis</a><a href="/ideas">Propón una idea</a><a href="/soporte">Soporte</a>
    <a href="/privacidad">Privacidad</a><a href="/aviso-legal">Aviso legal</a>
  </nav>
</div></footer>
</body>
</html>
"""


def card(a, up=""):
    return f"""<a class="card" href="{up}apps/{a['slug']}/" data-cat="{e(a['category'])}">
  <div class="head"><img src="{up}img/{a['slug']}.png" alt="" width="60" height="60" loading="lazy">
  <div><h3>{e(a['name'])}</h3><span class="tag">{e(a['category'])}</span>{' <span class="tag beta">🌱 Beta abierta</span>' if a.get('beta') else ''}</div></div>
  <p>{e(a['tagline'])}</p>
  <span class="more">Ver app →</span>
</a>"""


def build_index():
    cats = []
    for a in apps:
        if a["category"] not in cats:
            cats.append(a["category"])
    chips = '<button class="chip" aria-pressed="true" data-f="*">Todas</button>' + "".join(
        f'<button class="chip" aria-pressed="false" data-f="{e(c)}">{e(c)}</button>' for c in cats)
    icons = "".join(f'<img src="img/{a["slug"]}.png" alt="{e(a["name"])}" width="58" height="58">' for a in apps)
    body = f"""
<div class="hero"><div class="wrap">
  <h1>Apps sencillas para <em>tu día a día</em>.</h1>
  <p>Appsis360 reúne aplicaciones pensadas para resolver problemas concretos: entrenar y seguir partidos, controlar tu tiempo, hacer la compra en familia, organizar el amigo invisible, saber quién ha pagado un evento, decidir qué ver esta noche o moverte por Mallorca. Se abren en el navegador, se instalan en el móvil y funcionan sin conexión.</p>
  <div class="row"><a class="btn btn-gold" href="#apps">Ver las apps</a><a class="btn btn-ghost" href="/ideas">Propón una idea</a></div>
  <div class="hero-icons" aria-label="Apps de Appsis360">{icons}</div>
</div></div>

{problemas_portada()}
<section id="apps"><div class="wrap">
  <p class="eyebrow">Catálogo</p>
  <h2>Todas nuestras apps</h2>
  <p class="lead">Elige una, ábrela y úsala al momento. No hace falta descargar nada de una tienda.</p>
  <div class="filters" role="group" aria-label="Filtrar por categoría">{chips}</div>
  <div class="grid" id="catalogo">{"".join(card(a) for a in apps)}</div>
</div></section>

{temas_portada()}
{blog_portada()}
<section class="why"><div class="wrap">
  <p class="eyebrow">Por qué Appsis360</p>
  <h2>Hechas para usarse, no para complicarte</h2>
  <div class="grid" style="margin-top:28px">
    <div><div class="ico">⚡</div><h3>Al instante</h3><p>Se abren con un enlace y se instalan en el móvil o el ordenador en un minuto.</p></div>
    <div><div class="ico">📶</div><h3>Sin cobertura</h3><p>Siguen funcionando en el campo, en el súper o en el metro.</p></div>
    <div><div class="ico">🔒</div><h3>Tus datos, tuyos</h3><p>Por defecto, lo que guardas se queda en tu dispositivo. Sin publicidad ni rastreo.</p></div>
    <div><div class="ico">🎯</div><h3>Para un problema concreto</h3><p>Cada app hace una cosa y la hace bien, sin menús infinitos.</p></div>
  </div>
</div></section>

<section><div class="wrap" style="text-align:center">
  <h2>¿Echas algo en falta?</h2>
  <p class="lead" style="margin:0 auto 28px">Las apps mejoran con lo que proponen quienes las usan. Cuéntanos tu idea o qué podría funcionar mejor.</p>
  <a class="btn btn-dark" href="/ideas">Propón una idea</a>
</div></section>

<script src="/js/catalogo.js" defer></script>
"""
    return page("Appsis360 · Apps web para fútbol base, productividad, hogar, celebraciones y movilidad",
                "Appsis360 reúne apps web para fútbol base, productividad, hogar, celebraciones y movilidad: StatBench360, Time360, ShopList360, NextStop360 y más.",
                body, current="apps", ld={
                    "@context": "https://schema.org", "@graph": [
                        {"@type": "Organization", "name": "Appsis360", "url": DOMINIO + "/",
                         "logo": DOMINIO + "/img/logo.svg", "email": EMAIL, "sameAs": [INSTAGRAM, FACEBOOK]},
                        {"@type": "WebSite", "name": "Appsis360", "url": DOMINIO + "/", "inLanguage": "es"},
                        {"@type": "ItemList", "itemListElement": [
                            {"@type": "ListItem", "position": i + 1, "url": f"{DOMINIO}/apps/{a['slug']}/", "name": a["name"]}
                            for i, a in enumerate(apps)]}]})


def beta_box(a):
    if not a.get("beta"):
        return ""
    dev = f"<br><b>🛠️ En desarrollo.</b> {e(a['dev_note'])}" if a.get("dev_note") else ""
    return f"""<div class="wrap"><div class="betabox">
  <div><b>🌱 Beta abierta.</b> {e(a['name'])} ya se puede usar, pero está en sus primeras pruebas: es una semilla que crece con lo que nos cuentan quienes la usan. Puede que encuentres fallos o cosas por pulir.<br><b>🧪 {e(a.get('demo_label', 'Datos ficticios.'))}</b> {e(a.get('demo_note', 'Los datos de las capturas son una simulación para que puedas empezar a probarla.'))}{dev}</div>
  <a class="btn btn-dark" href="/ideas?app={a['slug']}">Ayúdanos a probarla</a>
</div></div>"""


def faq_html(a):
    """Preguntas frecuentes visibles en la ficha (también van como FAQPage en los datos estructurados)."""
    if not a.get("faq"):
        return ""
    items = "".join(f'<div class="faq-item"><h3>{e(f["q"])}</h3><p>{e(f["a"])}</p></div>' for f in a["faq"])
    return f"""<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">Preguntas frecuentes sobre {e(a['name'])}</h2>
  <div class="faq">{items}</div>
</div></section>"""


def combina_html(a):
    """Otra app de la familia que complementa a esta: cuándo usar cada una."""
    c = a.get("combina")
    if not c:
        return ""
    o = next(x for x in apps if x["slug"] == c["app"])
    return f"""<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">Va bien con {e(o['name'])}</h2>
  <p class="lead">{e(c['texto'])}</p>
  <p><a class="btn btn-dark" href="/apps/{o['slug']}/">Ver {e(o['name'])}</a></p>
</div></section>"""


def build_app(a):
    feats = "".join(f"<li>{e(f)}</li>" for f in a["features"])
    others = [o for o in apps if o["slug"] != a["slug"] and o["category"] == a["category"]][:3] or \
             [o for o in apps if o["slug"] != a["slug"]][:3]
    body = f"""
<div class="app-hero" style="background:linear-gradient(135deg,{a['color']} 0%,var(--navy) 85%)"><div class="wrap">
  <img src="../../img/{a['slug']}.png" alt="Icono de {e(a['name'])}" width="128" height="128">
  <div>
    <a class="crumb" href="/#apps">← Todas las apps · {e(a['category'])}</a>
    <h1>{e(a['name'])}{' <span class="tag beta big">🌱 Beta abierta</span>' if a.get('beta') else ''}</h1>
    <p>{e(a['tagline'])}</p>
    <div class="row"><a class="btn btn-gold" href="{a['url']}">Abrir {e(a['name'])} →</a><a class="btn btn-ghost" href="/apps/{a['slug']}/manual/">Manual de uso</a></div>
  </div>
</div></div>
{beta_box(a)}
<section class="gallery"><div class="wrap">
  <h2>Así funciona</h2>
  <p class="muted-note">{e(a.get('shots_note', 'Capturas con datos ficticios, creados para mostrar la app.'))}</p>
  <div class="shots">{"".join(f'<figure><img src="../../{s["src"]}" alt="{e(s["caption"])}" width="540" height="1168" loading="lazy"><figcaption>{e(s["caption"])}</figcaption></figure>' for s in a.get("shots", []))}</div>
</div></section>
<section><div class="wrap two">
  <div>
    <h2>Qué es</h2>
    <p class="lead">{e(a['description'])}</p>
    <h2 style="font-size:26px">Qué puedes hacer</h2>
    <ul class="feat">{feats}</ul>
  </div>
  <aside style="display:grid;gap:20px;align-content:start">
    <div class="panel"><h3>Instálala en un minuto</h3>
      <ol class="steps">
        <li><b>Android:</b> ábrela en Chrome y pulsa «Instalar» (o menú ⋮ → Añadir a pantalla de inicio).</li>
        <li><b>iPhone:</b> ábrela en Safari, pulsa Compartir y «Añadir a pantalla de inicio».</li>
        <li><b>Ordenador:</b> en Chrome o Edge, pulsa el icono de instalar en la barra de direcciones.</li>
      </ol>
      <p style="margin:14px 0 0"><a class="btn btn-dark" href="{a['url']}">Abrir la app</a></p>
    </div>
    <div class="panel"><h3>Tus datos</h3><p style="margin:0;color:var(--muted)">{e(DATOS.get(a['slug'], ''))} <a href="/privacidad">Más información</a>.</p></div>
    <div class="panel"><h3>Consejos y novedades</h3><p style="margin:0 0 14px;color:var(--muted)">Trucos para sacarle partido a {e(a['name'])} y las mejoras de cada versión.</p><div class="row"><a class="btn btn-dark" href="{INSTAGRAM}" rel="noopener" target="_blank">Instagram</a><a class="btn btn-dark" href="{FACEBOOK}" rel="noopener" target="_blank">Facebook</a></div></div>
    <div class="panel"><h3>¿Una idea para {e(a['name'])}?</h3><p style="margin:0 0 14px;color:var(--muted)">Las mejoras salen de lo que proponen quienes la usan.</p><a class="btn btn-dark" href="/ideas?app={a['slug']}">Propón una mejora</a></div>
  </aside>
</div></section>
{combina_html(a)}
{guias_app(a)}
{faq_html(a)}
<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">También te puede interesar</h2>
  <div class="grid" style="margin-top:20px">{"".join(card(o, '../../') for o in others)}</div>
</div></section>
"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": a["name"], "url": a["url"], "description": a["description"],
         "applicationCategory": {"Fútbol": "SportsApplication", "Productividad": "BusinessApplication",
                                 "Hogar": "LifestyleApplication", "Celebraciones": "LifestyleApplication", "Movilidad": "TravelApplication", "Ocio": "EntertainmentApplication"}.get(a["category"], "WebApplication"),
         "operatingSystem": "Web, Android, iOS, Windows, macOS", "inLanguage": "es",
         "image": f"{DOMINIO}/img/{a['slug']}.png",
         "screenshot": [f"{DOMINIO}/{s['src']}" for s in a.get("shots", [])],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
         "publisher": {"@type": "Organization", "name": "Appsis360", "url": DOMINIO + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Appsis360", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": a["name"], "item": f"{DOMINIO}/apps/{a['slug']}/"}]}]}
    if a.get("faq"):
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in a["faq"]]})
    og = f"img/og/{a['slug']}.png"
    return page(f"{a['name']} · {a['seo_title']} | Appsis360",
                f"{a['name']}: {a['tagline']} {a['description'][:110].rsplit(' ', 1)[0]}…",
                body, depth=2, path=f"apps/{a['slug']}/", ld=ld,
                image=og if os.path.exists(f"public/{og}") else "img/og.png")


def build_manual(a):
    m = MANUALES[a["slug"]]
    toc = "".join(f'<a href="#{sid}">{e(tit)}</a>' for sid, tit, _ in m["sections"])
    secs = "".join(f'<h2 id="{sid}">{e(tit)}</h2>{body}' for sid, tit, body in m["sections"])
    body = f"""<section><div class="wrap doc">
<a class="crumb" href="/apps/{a['slug']}/">← Volver a {e(a['name'])}</a>
<h1 style="margin-top:12px">Manual de {e(a['name'])}</h1>
<p class="lead">{e(m['intro'])}</p>
<p><a class="btn btn-gold" href="{a['url']}">Abrir {e(a['name'])} →</a></p>
<nav class="toc" aria-label="Contenido"><b>Contenido</b>{toc}</nav>
{secs}
<h2>¿Algo no queda claro?</h2>
<p>Si echas en falta algo en este manual o en la app, <a href="/ideas?app={a['slug']}">cuéntanoslo</a>. Las mejoras salen de lo que proponen quienes la usan.</p>
</div></section>"""
    return page(f"Manual de {a['name']} · Cómo usar {a['name']} | Appsis360",
                f"Guía de uso de {a['name']}: {m['intro']}", body, depth=3, path=f"apps/{a['slug']}/manual/")


def build_soporte():
    rows = "".join(f'<li><a href="/apps/{a["slug"]}/">{e(a["name"])}</a> · <a href="/apps/{a["slug"]}/manual/">manual de uso</a> · <a href="{a["url"]}">abrir</a></li>' for a in apps)
    body = f"""<section><div class="wrap doc">
<a class="crumb" href="/">← Volver al inicio</a>

<h1>Soporte</h1>
<p class="lead">Cómo cuidamos las apps y cómo puedes ayudarnos a mejorarlas.</p>
<h2>Cómo funciona</h2>
<p>Las apps de Appsis360 son gratuitas y se ofrecen tal cual. Se van actualizando periódicamente según las necesidades y los problemas que detectan quienes las usan: cada propuesta que llega se lee y ayuda a decidir qué se mejora en las próximas versiones.</p>
<p><b>No ofrecemos servicio de soporte ni atención al público</b>, y no podemos comprometernos a responder cada mensaje ni a hacerlo en un plazo concreto. Cuando una propuesta necesite aclaración, y nos hayas dejado tu email, puede que te escribamos.</p>
<p><a class="btn btn-dark" href="/ideas">Propón una idea o avisa de un fallo</a></p>
<h2>Manuales de uso</h2>
<p>Cada app tiene su manual con los primeros pasos y todo lo que puedes hacer con ella. Los encontrarás en la lista de abajo y en la ficha de cada app.</p>
<h2>Si algo no funciona</h2>
<ul><li>Cierra la app del todo y vuelve a abrirla con conexión: así se carga la última versión.</li><li>Comprueba que usas un navegador actualizado (Chrome, Safari, Edge o Firefox).</li><li>Si el fallo sigue, cuéntalo en el formulario indicando la app, tu dispositivo y qué estabas haciendo.</li></ul>
<h2>Preguntas frecuentes</h2>
<p><b>¿Tengo que descargarla de una tienda?</b><br>No. Las apps se abren desde el navegador y se instalan desde él en el móvil o el ordenador.</p>
<p><b>¿Funcionan sin conexión?</b><br>Sí. Ábrelas una vez con conexión y después funcionan sin cobertura.</p>
<p><b>¿Puedo perder mis datos?</b><br>En las apps que guardan los datos en tu dispositivo, si borras los datos del navegador o desinstalas la app se borran también. Usa la opción de exportar o copia de seguridad de cada app de vez en cuando.</p>
<h2>Nuestras apps</h2>
<ul>{rows}</ul>
</div></section>"""
    return page("Soporte · Appsis360", "Cómo funcionan las actualizaciones de las apps de Appsis360 y cómo proponer mejoras.", body, current="soporte", path="soporte")


def build_ideas():
    opts = '<option value="general">Appsis360 en general / una app nueva</option>' + "".join(
        f'<option value="{a["slug"]}">{e(a["name"])}</option>' for a in apps)
    body = f"""<section><div class="wrap doc">
<a class="crumb" href="/">← Volver al inicio</a>

<h1>Propón una idea</h1>
<p class="lead">¿Echas algo en falta, has encontrado un fallo o tienes la idea para una app nueva? Cuéntanoslo. Leemos todas las propuestas y nos ayudan a decidir qué mejorar.</p>
<form id="ideaForm" class="form" method="post" action="/api/ideas" novalidate>
  <label><span>Sobre qué app</span><select name="app" id="fApp">{opts}</select></label>
  <fieldset class="seg"><legend>Tipo</legend>
    <label><input type="radio" name="tipo" value="idea" checked> Idea o mejora</label>
    <label><input type="radio" name="tipo" value="fallo"> Algo no funciona</label>
    <label><input type="radio" name="tipo" value="nueva"> App nueva</label>
  </fieldset>
  <label><span>Tu propuesta <span class="req">*</span></span><textarea name="mensaje" rows="7" maxlength="3000" required placeholder="Explícanos qué necesitas o qué ha pasado. Si es un fallo, dinos tu dispositivo y navegador."></textarea></label>
  <div class="row2">
    <label><span>Nombre <small>(opcional)</small></span><input name="nombre" maxlength="80" autocomplete="name"></label>
    <label><span>Email <small>(opcional, por si necesitamos aclarar algo)</small></span><input name="email" type="email" maxlength="120" autocomplete="email"></label>
  </div>
  <label class="hp" aria-hidden="true">No rellenar<input name="web" tabindex="-1" autocomplete="off"></label>
  <input type="hidden" name="t" id="fT">
  <label class="chk"><input type="checkbox" name="acepto" required><span>He leído la <a href="/privacidad">política de privacidad</a> y acepto que se use lo que envío para valorar la propuesta.</span></label>
  <button class="btn btn-dark" type="submit" id="fBtn">Enviar propuesta</button>
  <p class="fmsg" id="fMsg" role="status" aria-live="polite"></p>
</form>
<div class="note" style="margin-top:28px">Las apps son gratuitas y se mejoran periódicamente según lo que proponen quienes las usan. No ofrecemos soporte ni atención al público, así que no podemos responder a cada mensaje. <a href="/soporte">Más información</a>.</div>
</div></section>
<script src="/js/ideas.js" defer></script>"""
    return page("Propón una idea · Appsis360", "Propón mejoras, avisa de fallos o sugiere una app nueva para Appsis360.", body, current="ideas", path="ideas")


def build_privacidad():
    per_app = "".join(f"<li id=\"{a['slug']}\"><b>{e(a['name'])}.</b> {e(DATOS.get(a['slug'], ''))}</li>" for a in apps)
    body = f"""<section><div class="wrap doc">
<a class="crumb" href="/">← Volver al inicio</a>

<h1>Política de privacidad</h1>
<p>Última actualización: {date.today().strftime('%d/%m/%Y')}</p>
<h2>Responsable</h2>
<p>{TITULAR['nombre']}{(', NIF ' + TITULAR['nif']) if TITULAR['nif'] else ''}{(', con domicilio en ' + TITULAR['domicilio']) if TITULAR['domicilio'] else ''}. Contacto: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2 id="compromiso">Nuestro compromiso</h2>
<p>En la web y en todas las apps de Appsis360:</p>
<ul>
<li>Lo que escribes solo se usa para que la web o la app funcione.</li>
<li>No vendemos, no cedemos ni compartimos tus datos con nadie para que los use. Los proveedores técnicos que alojan la web y los datos (Cloudflare, GitHub y Supabase) solo los guardan por cuenta nuestra.</li>
<li>No usamos tus datos para publicidad ni para hacer perfiles de nadie.</li>
<li>Nunca te contactaremos por usar una app: ni correos, ni llamadas, ni mensajes comerciales. Los avisos que activas son solo de la propia app; los recordatorios de temporada, unos pocos al año, solo llegan si has permitido los avisos de la app y se apagan con un toque. Solo te escribiremos si tú nos escribes antes o nos dejas tu email en el formulario de ideas, y solo para responderte.</li>
<li>Sin cuentas, sin anuncios y sin cookies de seguimiento.</li>
<li>Lo que se guarda en tu dispositivo es solo tuyo y lo puedes borrar cuando quieras.</li>
</ul>
<p>Cada app tiene en su pie un enlace «Privacidad» con este compromiso y lo que guarda esa app.</p>
<h2>Esta web</h2>
<p>appsis360.com no usa cookies de publicidad ni de seguimiento, ni herramientas de analítica de terceros como Google Analytics. Nuestro proveedor de alojamiento (Cloudflare) puede registrar datos técnicos de la conexión, como la dirección IP, para servir la web y protegerla frente a ataques.</p>
<h2 id="contador">Contador de uso</h2>
<p>Esta web y las apps cuentan cuántas visitas, instalaciones y aperturas hay. Solo se guardan totales por app y día en Supabase, sin tu dirección IP, tu identidad ni nada de lo que haces en la app. Para no contarte dos veces, se guarda una marca en tu navegador, que no te identifica. Como en cualquier conexión a internet, Supabase puede registrar datos técnicos, como la dirección IP, en sus registros de servidor; no los usamos para medir el uso. Si no quieres que se te cuente, abre la web o la app añadiendo <code>?nocontar=1</code> al final de la dirección.</p>
<h2 id="cookies">Cookies y almacenamiento en tu navegador</h2>
<p>No mostramos un aviso de cookies porque no usamos ninguna que necesite tu consentimiento. Solo se guarda en tu navegador:</p>
<ul>
<li><b>Lo que necesitan las apps para funcionar</b>: tus listas, cestas, partidos, preferencias o colores, para que sigan ahí cuando vuelvas. Se quedan en tu dispositivo hasta que los borras.</li>
<li><b>La marca del contador de uso</b>: la fecha de tu última visita a cada app, solo para no contarte dos veces el mismo día. No te identifica, no se comparte con nadie y solo sirve para saber cuántas visitas hay en total.</li>
<li><b>Cookies técnicas de Cloudflare</b>, si las pone, para proteger la web frente a ataques.</li>
</ul>
<p>Si prefieres que no se cuenten tus visitas a esta web, <a href="/?nocontar=1">pulsa aquí</a> (para deshacerlo, <a href="/?nocontar=0">aquí</a>). En cada app funciona igual añadiendo <code>?nocontar=1</code> a su dirección. También puedes borrar estos datos desde la configuración de tu navegador.</p>
<h2>Formulario de ideas</h2>
<p>Si usas el formulario de <a href="/ideas">propuestas</a>, recibimos lo que escribes y, si los indicas, tu nombre y tu email. Se envía por correo electrónico al titular a través de Cloudflare y se usa solo para valorar la propuesta y, si hace falta, pedirte una aclaración. Se conserva el tiempo necesario para ello. No se usa para enviarte publicidad.</p>
<h2>Las apps</h2>
<p>Las apps de Appsis360 están diseñadas para guardar la mínima información posible. Así trata los datos cada una:</p>
<ul>{per_app}</ul>
<p>Cuando una app usa Supabase, los datos se alojan en servidores de la Unión Europea o del Reino Unido (los de ShopList360, NextStop360, Time360, SecretGift360, PayList360, SofaClub360 y el contador de uso, en Londres). Solo se usan para que la función que has activado funcione; no se venden ni se ceden a terceros ni se usan para publicidad.</p>
<h2>Base legal y conservación</h2>
<p>Tratamos los datos porque los necesitas para usar la función que activas (ejecución del servicio) y los conservamos mientras la uses. Lo que se guarda en el servidor se borra solo cuando deja de usarse: los grupos de ShopList360, los clubes de PitchPlan360 y las listas de SofaClub360, tras 18 meses sin uso; los torneos de CupPlan360, tras 12 meses sin cambios; las listas de PayList360, 90 días después de cerrarlas; las votaciones y las salas de SecretGift360, a los 30 días. Las listas de deseos de SecretGift360 son la excepción: se conservan hasta que las borra quien las hizo. Los datos guardados solo en tu dispositivo puedes borrarlos tú en cualquier momento desde la app o borrando los datos del navegador.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Si crees que no hemos atendido bien tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
</div></section>"""
    return page("Política de privacidad · Appsis360", "Cómo tratan tus datos appsis360.com y las apps de Appsis360.", body, current="privacidad", path="privacidad")


def build_legal():
    body = f"""<section><div class="wrap doc">
<a class="crumb" href="/">← Volver al inicio</a>

<h1>Aviso legal</h1>
<h2>Titular</h2>
<p>En cumplimiento de la Ley 34/2002 de Servicios de la Sociedad de la Información (LSSI), se informa de que appsis360.com pertenece a:</p>
<ul><li>Titular: {TITULAR['nombre']}</li>{('<li>NIF: ' + TITULAR['nif'] + '</li>') if TITULAR['nif'] else ''}{('<li>Domicilio: ' + TITULAR['domicilio'] + '</li>') if TITULAR['domicilio'] else ''}<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Uso</h2>
<p>El acceso a esta web y a las apps es gratuito. Quien las usa se compromete a hacerlo de forma lícita y a no dañar su funcionamiento.</p>
<h2>Propiedad intelectual</h2>
<p>La marca Appsis360, los nombres de las apps, sus iconos y el diseño de esta web pertenecen a su titular. El código de algunas apps se publica con licencia abierta; en ese caso se aplica la licencia indicada en su repositorio.</p>
<h2>Responsabilidad</h2>
<p>Las apps se ofrecen tal cual. Trabajamos para que funcionen bien, pero no podemos garantizar que no haya errores ni interrupciones. Te recomendamos exportar o hacer copia de tus datos de vez en cuando.</p>
<h2>Legislación</h2>
<p>Se aplica la legislación española.</p>
</div></section>"""
    return page("Aviso legal · Appsis360", "Aviso legal de Appsis360.", body, path="aviso-legal")


def build_404():
    body = """<section><div class="wrap" style="text-align:center;padding:40px 0">
<h1 style="font-size:64px;margin:0">404</h1><p class="lead" style="margin:10px auto 28px">Esta página no existe.</p>
<a class="btn btn-dark" href="/">Volver a Appsis360</a></div></section>"""
    return page("Página no encontrada · Appsis360", "Página no encontrada.", body)


# ---------- Páginas por temática y blog ----------
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
POSTS = sorted([b for b in BLOG if b["fecha"] <= date.today().isoformat()], key=lambda b: (b["fecha"], b["slug"]), reverse=True)
APP = {a["slug"]: a for a in apps}
CAT = {k: {"nombre": n, "pagina": pg} for k, n, pg in CATS}
CATS_VIVAS = [k for k, n, pg in CATS if any(b["tema"] == k for b in POSTS)]


def fecha_txt(f):
    y, m, d = f.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {y}"


def minutos(html_txt):
    import re
    return max(2, round(len(re.sub("<[^>]+>", " ", html_txt).split()) / 200))


def post_card(b, up="/"):
    tag = f'<span class="tag">{e(CAT[b["tema"]]["nombre"])}</span>' if b.get("tema") in CAT else ""
    return f"""<a class="card post" href="/blog/{b['slug']}/">
  <div class="post-head"><span class="post-emoji" aria-hidden="true">{b.get('emoji', '📝')}</span>{tag}</div>
  <h3>{e(b['titulo'])}</h3>
  <p>{e(b['desc'])}</p>
  <span class="post-meta">{fecha_txt(b['fecha'])} · {minutos(b['cuerpo'])} min de lectura</span>
</a>"""


PROBLEMAS = [
    ("🛒", "«¿Qué faltaba?» en el súper", "Una lista que toda la familia ve y tacha al momento, con las recetas de la semana.", "shoplist360"),
    ("🎁", "Dos regalos iguales en Reyes", "Tu lista de deseos por WhatsApp: cada uno reserva en secreto y nadie repite.", "secretgift360"),
    ("💶", "Perseguir a quien no ha pagado", "Cada uno ve lo que le toca en su enlace y tú sabes quién falta.", "paylist360"),
    ("🚌", "Pasarte de parada o no saber cuándo pasa el bus", "La mejor ruta por Mallorca, las próximas salidas y un aviso antes de bajar.", "nextstop360"),
    ("⚽", "La libreta de los partidos, llena de tachones", "Convocatoria, partido en directo y acta en PDF desde la banda.", "statbench360"),
    ("📋", "Rehacer cada semana el horario de los campos", "El horario tipo una vez, y cada semana solo lo que cambia.", "pitchplan360"),
    ("🏆", "Un torneo con papeles y familias preguntando", "Calendario automático, actas en el móvil y resultados en directo.", "cupplan360"),
    ("📺", "¿En qué canal dan el partido?", "Lo que hay hoy, a qué hora y dónde verlo, y si es gratis.", "sporttext360"),
    ("🛋️", "Media hora eligiendo qué ver", "Una lista con tu gente y una propuesta que no haya visto nadie.", "sofaclub360"),
    ("⏱️", "No saber si un proyecto te sale a cuenta", "Cuenta tus horas con un toque y mira lo que te cuesta de verdad.", "time360"),
]


def problemas_portada():
    A = {a["slug"]: a for a in apps}
    c = "".join(f"""<a class="card problema" href="/apps/{slug}/" style="--tc:{A[slug]['color']}">
  <span class="pr-ico" aria-hidden="true">{ico}</span>
  <h3>{e(pr)}</h3>
  <p>{e(sol)}</p>
  <span class="more">{e(A[slug]['name'])} →</span>
</a>""" for ico, pr, sol, slug in PROBLEMAS)
    return f"""<section style="padding-bottom:0"><div class="wrap">
  <p class="eyebrow">¿Te suena?</p>
  <h2>Problemas de cada día, resueltos en un minuto</h2>
  <div class="grid problemas" style="margin-top:20px">{c}</div>
</div></section>"""


def temas_portada():
    b = "".join(f"""<a class="tema-banner" href="/{slug}/" style="--tc:{t['color']}">
  <span class="tema-ico" aria-hidden="true">{t['ico']}</span>
  <span><b>{e(t['banner'][0])}</b><br>{e(t['banner'][1])}</span>
  <span class="more">{e(t['banner'][2])} →</span>
</a>""" for slug, t in TEMAS.items())
    return f'<section style="padding-top:0"><div class="wrap" style="display:grid;gap:16px">{b}</div></section>' 


def blog_portada():
    if not POSTS:
        return ""
    return f"""<section style="padding-top:0"><div class="wrap">
  <p class="eyebrow">Blog</p>
  <h2>Guías para el día a día</h2>
  <div class="grid" style="margin-top:20px">{"".join(post_card(b) for b in POSTS[:3])}</div>
  <p style="margin-top:20px"><a class="btn btn-dark" href="/blog/">Ver todos los artículos</a></p>
</div></section>"""


def guias_app(a):
    rel = [b for b in POSTS if a["slug"] in b["apps"]][:3]
    if not rel:
        return ""
    return f"""<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">Guías relacionadas</h2>
  <div class="grid" style="margin-top:20px">{"".join(post_card(b) for b in rel)}</div>
</div></section>"""


def build_tema(slug, t):
    perfiles = "".join(f"""<div class="panel"><div class="ico" aria-hidden="true">{ico}</div><h3>{e(tit)}</h3><p style="color:var(--muted)">{e(txt)}</p>
  <a class="more" href="/apps/{app}/">{e(APP[app]['name'])} →</a></div>""" for ico, tit, txt, app in t["perfiles"])
    guias = [b for b in POSTS if b["tema"] == t["cat"]]
    faq = "".join(f'<div class="faq-item"><h3>{e(q)}</h3><p>{e(r)}</p></div>' for q, r in t["faq"])
    body = f"""
<div class="app-hero" style="background:linear-gradient(135deg,{t['color']} 0%,var(--navy) 85%)"><div class="wrap" style="display:block">
  <a class="crumb" href="/#apps">← Todas las apps</a>
  <h1>{t['h1']}</h1>
  <p style="max-width:760px">{e(t['intro'])}</p>
  <div class="row"><a class="btn btn-gold" href="#apps-tema">Ver las apps</a>{'<a class="btn btn-ghost" href="#guias">Leer las guías</a>' if guias else ''}</div>
</div></div>
<section id="apps-tema"><div class="wrap">
  <p class="eyebrow">Las apps</p>
  <h2>{e(t['titulo'])}</h2>
  <div class="grid" style="margin-top:20px">{"".join(card(APP[x], '/') for x in t['apps'])}</div>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <p class="eyebrow">Para quién</p>
  <h2>{e(t['papeles'])}</h2>
  <div class="grid" style="margin-top:20px">{perfiles}</div>
</div></section>
{f"""<section id="guias" style="padding-top:0"><div class="wrap">
  <p class="eyebrow">Guías</p>
  <h2>Aprende a sacarles partido</h2>
  <div class="grid" style="margin-top:20px">{"".join(post_card(b) for b in guias)}</div>
  <p style="margin-top:20px"><a class="btn btn-dark" href="/blog/{t['cat']}/">Todos los artículos de {e(CAT[t['cat']]['nombre'])}</a></p>
</div></section>""" if guias else ""}
<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">Preguntas frecuentes</h2>
  <div class="faq">{faq}</div>
  <p style="margin-top:24px"><a class="btn btn-dark" href="/ideas">¿Echas algo en falta? Propón una idea</a></p>
</div></section>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": t["titulo"], "description": t["desc"], "url": f"{DOMINIO}/{slug}/", "inLanguage": "es",
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{DOMINIO}/apps/{x}/", "name": APP[x]["name"]} for i, x in enumerate(t["apps"])]}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in t["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Appsis360", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": t["titulo"], "item": f"{DOMINIO}/{slug}/"}]}]}
    return page(t["seo"], t["desc"], body, depth=1, path=f"{slug}/", ld=ld,
                image=f"img/og/{slug}.png" if os.path.exists(f"public/img/og/{slug}.png") else "img/og.png")


def blog_filtros(actual=""):
    def chip(k, n, href):
        return f'<a class="chip" href="{href}" aria-pressed="{"true" if k == actual else "false"}"{" aria-current=page" if k == actual else ""}>{e(n)}</a>'
    return '<nav class="filters" aria-label="Temáticas del blog">' + chip("", "Todos", "/blog/") + "".join(
        chip(k, CAT[k]["nombre"], f"/blog/{k}/") for k in CATS_VIVAS) + "</nav>"


def build_blog_index(cat=""):
    lista = [b for b in POSTS if not cat or b["tema"] == cat]
    if cat:
        c = CAT[cat]
        pag = TEMAS.get(c["pagina"]) if c["pagina"] else None
        titulo, lead = f"Blog · {c['nombre']}", f"Guías prácticas de {c['nombre'].lower()}." + (f' Las apps de esta temática, en <a href="/{c["pagina"]}/">{e(pag["titulo"].lower())}</a>.' if pag else "")
        path, seo = f"blog/{cat}/", f"Blog de {c['nombre']} · Guías prácticas | Appsis360"
        desc = f"Artículos y guías prácticas de {c['nombre'].lower()} del blog de Appsis360."
        crumb = '<a class="crumb" href="/blog/">← Todo el blog</a>'
    else:
        titulo, lead = "Blog de Appsis360", "Guías prácticas para entrenadores, familias y cualquiera que quiera organizarse mejor: fútbol base, compras, celebraciones, cuentas compartidas, series y pelis."
        path, seo = "blog/", "Blog · Guías prácticas | Appsis360"
        desc = "Guías prácticas de Appsis360: estadísticas y torneos de fútbol base, compras en familia, regalos, cuentas compartidas, series y películas."
        crumb = '<a class="crumb" href="/">← Volver al inicio</a>'
    body = f"""<section><div class="wrap">
  {crumb}
  <h1 style="margin-top:12px">{e(titulo)}</h1>
  <p class="lead">{lead}</p>
  {blog_filtros(cat)}
  <div class="grid" style="margin-top:24px">{"".join(post_card(b) for b in lista)}</div>
</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "Blog" if not cat else "CollectionPage", "name": titulo, "url": f"{DOMINIO}/{path}", "inLanguage": "es",
          ("blogPost" if not cat else "hasPart"): [{"@type": "BlogPosting", "headline": b["titulo"], "url": f"{DOMINIO}/blog/{b['slug']}/", "datePublished": b["fecha"]} for b in lista]}
    return page(seo, desc, body, depth=2 if cat else 1, current="blog", path=path, ld=ld)


def build_post(b):
    rel = [APP[x] for x in b["apps"] if x in APP]
    otros = [x for x in POSTS if x["slug"] != b["slug"] and (x["tema"] == b["tema"] and b["tema"])][:3] or \
            [x for x in POSTS if x["slug"] != b["slug"]][:3]
    tema = CAT.get(b["tema"])
    app_box = "".join(f"""<div class="panel post-app"><img src="/img/{a['slug']}.png" alt="" width="56" height="56">
  <div><h3 style="margin:0">{e(a['name'])}</h3><p style="margin:4px 0 12px;color:var(--muted)">{e(a['tagline'])}</p>
  <a class="btn btn-gold" href="{a['url']}">Probar {e(a['name'])} gratis →</a> <a class="btn btn-ghost" href="/apps/{a['slug']}/">Ver la app</a></div></div>""" for a in rel)
    body = f"""<article><section><div class="wrap doc">
<a class="crumb" href="/blog/">← Blog</a>{f' <a class="crumb" href="/blog/{b["tema"]}/">· {e(tema["nombre"])}</a>' if tema else ''}
<h1 style="margin-top:12px">{e(b['titulo'])}</h1>
<p class="post-meta">{fecha_txt(b['fecha'])} · {minutos(b['cuerpo'])} min de lectura</p>
<p class="lead">{e(b['desc'])}</p>
{b['cuerpo']}
{app_box}
</div></section></article>
<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">Sigue leyendo</h2>
  <div class="grid" style="margin-top:20px">{"".join(post_card(x) for x in otros)}</div>
</div></section>"""
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Appsis360", "item": DOMINIO + "/"},
              {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{DOMINIO}/blog/"},
              {"@type": "ListItem", "position": 3, "name": b["titulo"], "item": f"{DOMINIO}/blog/{b['slug']}/"}]
    if tema:
        crumbs.insert(2, {"@type": "ListItem", "position": 3, "name": tema["nombre"], "item": f"{DOMINIO}/blog/{b['tema']}/"})
        crumbs[3]["position"] = 4
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": b["titulo"], "description": b["desc"], "datePublished": b["fecha"], "dateModified": b.get("actualizado", b["fecha"]),
         "inLanguage": "es", "url": f"{DOMINIO}/blog/{b['slug']}/", "mainEntityOfPage": f"{DOMINIO}/blog/{b['slug']}/",
         "image": f"{DOMINIO}/img/og/blog/{b['slug']}.png" if os.path.exists(f"public/img/og/blog/{b['slug']}.png") else f"{DOMINIO}/img/og.png",
         "author": {"@type": "Organization", "name": "Appsis360", "url": DOMINIO + "/"},
         "publisher": {"@type": "Organization", "name": "Appsis360", "logo": {"@type": "ImageObject", "url": DOMINIO + "/img/logo.svg"}},
         "about": [{"@type": "SoftwareApplication", "name": a["name"], "url": a["url"]} for a in rel]},
        {"@type": "BreadcrumbList", "itemListElement": crumbs}]}
    og = f"img/og/blog/{b['slug']}.png"
    return page(f"{b['titulo']} | Appsis360", b["desc"], body, depth=2, current="blog", path=f"blog/{b['slug']}/", ld=ld,
                image=og if os.path.exists(f"public/{og}") else "img/og.png")


def build_feed():
    from email.utils import format_datetime
    from datetime import datetime, timezone
    items = "".join(f"""  <item><title>{e(b['titulo'])}</title><link>{DOMINIO}/blog/{b['slug']}/</link><guid>{DOMINIO}/blog/{b['slug']}/</guid>
    <pubDate>{format_datetime(datetime.fromisoformat(b['fecha']).replace(hour=9, tzinfo=timezone.utc))}</pubDate><description>{e(b['desc'])}</description></item>
""" for b in POSTS)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Blog de Appsis360</title><link>{DOMINIO}/blog/</link><description>Guías prácticas de Appsis360</description><language>es</language>
{items}</channel></rss>
"""


def write(path, content):
    path = os.path.join("public", path)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)


write("index.html", build_index())
write("soporte.html", build_soporte())
write("ideas.html", build_ideas())
write("privacidad.html", build_privacidad())
write("aviso-legal.html", build_legal())
write("404.html", build_404().replace('href="styles.css"', 'href="/styles.css"').replace('src="img/', 'src="/img/'))  # se sirve desde cualquier ruta
for slug, t in TEMAS.items():
    write(f"{slug}/index.html", build_tema(slug, t))
write("blog/index.html", build_blog_index())
for k in CATS_VIVAS:
    write(f"blog/{k}/index.html", build_blog_index(k))
write("blog/feed.xml", build_feed())
for b in POSTS:
    write(f"blog/{b['slug']}/index.html", build_post(b))
for a in apps:
    write(f"apps/{a['slug']}/index.html", build_app(a))
    write(f"apps/{a['slug']}/manual/index.html", build_manual(a))
urls = ["", "ideas", "soporte", "privacidad", "aviso-legal"] + [f"{t}/" for t in TEMAS] + ["blog/"] + [f"blog/{k}/" for k in CATS_VIVAS] + [f"blog/{b['slug']}/" for b in POSTS] + [f"apps/{a['slug']}/" for a in apps] + [f"apps/{a['slug']}/manual/" for a in apps]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{DOMINIO}/{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
print("Web generada:", len(apps), "apps")
