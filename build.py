#!/usr/bin/env python3
"""Genera la web de Appsis360 a partir de apps.json.

Uso:  python3 build.py
Para añadir una app: añádela en apps.json, pon su icono en img/<slug>.png y vuelve a ejecutar.
Los datos del titular (aviso legal) están en TITULAR, más abajo.
"""
import json, html, os
from datetime import date

DOMINIO = "https://appsis360.com"
EMAIL = "soporte@appsis360.com"
# Datos del titular. Añade "nif" y "domicilio" cuando los tengas (la LSSI los exige).
TITULAR = {
    "nombre": "Appsis SL",
    "nif": "",
    "domicilio": "",
}

# Cómo trata los datos cada app (resumen para la política de privacidad).
DATOS = {
    "statbench360": "Los partidos, la plantilla y el histórico se guardan solo en tu dispositivo. Si activas el modo online de un equipo, esos datos se guardan en un servidor de Supabase en la Unión Europea para compartirlos con tu cuerpo técnico.",
    "cupplan360": "La plantilla, los grupos, los partidos y los planes se guardan solo en tu dispositivo. Si activas la parte online para familias, los datos del torneo que decidas publicar se guardan en Supabase.",
    "pitchplan360": "Los equipos, horarios y semanas se guardan solo en tu dispositivo. Los PDF y los mensajes de WhatsApp los generas y envías tú.",
    "time360": "Los proyectos, las horas y las propuestas se guardan en tu dispositivo. Si activas la sincronización, se guardan también en tu cuenta de Supabase para tenerlos en varios ordenadores.",
    "shoplist360": "Las listas y cestas compartidas se guardan en Supabase para que los miembros de tu grupo las vean. Si activas los avisos, se guarda la suscripción de notificaciones de tu navegador.",
    "nextstop360": "Tu ubicación se usa en tu dispositivo para calcular la ruta y avisarte en tu parada; no se guarda. Si compartes un viaje en directo, la información del viaje se guarda temporalmente en Supabase para que quien lo sigue pueda verlo.",
}

apps = json.load(open("apps.json", encoding="utf-8"))
e = html.escape
YEAR = date.today().year


def page(title, desc, body, depth=0, current="", path="", ld=None, image="img/og.png"):
    up = "../" * depth
    nav = [("Apps", f"{up}index.html#apps", "apps"), ("Soporte", f"{up}soporte.html", "soporte"),
           ("Privacidad", f"{up}privacidad.html", "privacidad")]
    navh = "".join(
        f'<a href="{h}"{" aria-current=page" if k == current else ""}{" class=hide-sm" if k == "privacidad" else ""}>{t}</a>'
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
<meta name="theme-color" content="#0B1A33">
<link rel="icon" href="{up}img/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}styles.css">
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{up}index.html"><img src="{up}img/logo.svg" alt="">Appsis360</a>
  <nav class="nav" aria-label="Principal">{navh}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div><a class="brand" href="{up}index.html"><img src="{up}img/logo.svg" alt="" width="28" height="28">Appsis360</a>
  <p style="margin:10px 0 0">© {YEAR} Appsis SL · Apps sencillas que resuelven cosas reales.</p></div>
  <nav aria-label="Legal">
    <a href="{up}soporte.html">Soporte</a><a href="{up}privacidad.html">Privacidad</a>
    <a href="{up}aviso-legal.html">Aviso legal</a><a href="mailto:{EMAIL}">{EMAIL}</a>
  </nav>
</div></footer>
</body>
</html>
"""


def card(a, up=""):
    return f"""<a class="card" href="{up}apps/{a['slug']}/" data-cat="{e(a['category'])}">
  <div class="head"><img src="{up}img/{a['slug']}.png" alt="" width="60" height="60" loading="lazy">
  <div><h3>{e(a['name'])}</h3><span class="tag">{e(a['category'])}</span></div></div>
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
  <p>Appsis360 reúne aplicaciones pensadas para resolver problemas concretos: entrenar y seguir partidos, controlar tu tiempo, hacer la compra en familia o moverte por Mallorca. Se abren en el navegador, se instalan en el móvil y funcionan sin conexión.</p>
  <div class="row"><a class="btn btn-gold" href="#apps">Ver las apps</a><a class="btn btn-ghost" href="soporte.html">Contacto</a></div>
  <div class="hero-icons" aria-label="Apps de Appsis360">{icons}</div>
</div></div>

<section id="apps"><div class="wrap">
  <p class="eyebrow">Catálogo</p>
  <h2>Todas nuestras apps</h2>
  <p class="lead">Elige una, ábrela y úsala al momento. No hace falta descargar nada de una tienda.</p>
  <div class="filters" role="group" aria-label="Filtrar por categoría">{chips}</div>
  <div class="grid" id="catalogo">{"".join(card(a) for a in apps)}</div>
</div></section>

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
  <h2>¿Tienes una idea o necesitas una app a medida?</h2>
  <p class="lead" style="margin:0 auto 28px">Cuéntanos qué necesitas y te respondemos.</p>
  <a class="btn btn-dark" href="mailto:{EMAIL}">Escríbenos</a>
</div></section>

<script>
document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>{{
  document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===b));
  const f=b.dataset.f;
  document.querySelectorAll('#catalogo .card').forEach(c=>c.hidden=!(f==='*'||c.dataset.cat===f));
}}));
</script>
"""
    return page("Appsis360 · Apps web para fútbol base, productividad, hogar y movilidad",
                "Appsis360 reúne apps web para fútbol base, productividad, hogar y movilidad: StatBench360, Time360, ShopList360, NextStop360 y más.",
                body, current="apps", ld={
                    "@context": "https://schema.org", "@graph": [
                        {"@type": "Organization", "name": "Appsis SL", "alternateName": "Appsis360", "url": DOMINIO + "/",
                         "logo": DOMINIO + "/img/logo.svg", "email": EMAIL},
                        {"@type": "WebSite", "name": "Appsis360", "url": DOMINIO + "/", "inLanguage": "es"},
                        {"@type": "ItemList", "itemListElement": [
                            {"@type": "ListItem", "position": i + 1, "url": f"{DOMINIO}/apps/{a['slug']}/", "name": a["name"]}
                            for i, a in enumerate(apps)]}]})


def build_app(a):
    feats = "".join(f"<li>{e(f)}</li>" for f in a["features"])
    others = [o for o in apps if o["slug"] != a["slug"] and o["category"] == a["category"]][:3] or \
             [o for o in apps if o["slug"] != a["slug"]][:3]
    body = f"""
<div class="app-hero" style="background:linear-gradient(135deg,{a['color']} 0%,var(--navy) 85%)"><div class="wrap">
  <img src="../../img/{a['slug']}.png" alt="Icono de {e(a['name'])}" width="128" height="128">
  <div>
    <a class="crumb" href="../../index.html#apps">← Todas las apps · {e(a['category'])}</a>
    <h1>{e(a['name'])}</h1>
    <p>{e(a['tagline'])}</p>
    <a class="btn btn-gold" href="{a['url']}">Abrir {e(a['name'])} →</a>
  </div>
</div></div>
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
    <div class="panel"><h3>Tus datos</h3><p style="margin:0;color:var(--muted)">{e(DATOS.get(a['slug'], ''))} <a href="../../privacidad.html">Más información</a>.</p></div>
    <div class="panel"><h3>¿Dudas o sugerencias?</h3><p style="margin:0;color:var(--muted)">Escríbenos a <a href="mailto:{EMAIL}?subject={e(a['name'])}">{EMAIL}</a>.</p></div>
  </aside>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <h2 style="font-size:26px">También te puede interesar</h2>
  <div class="grid" style="margin-top:20px">{"".join(card(o, '../../') for o in others)}</div>
</div></section>
"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": a["name"], "url": a["url"], "description": a["description"],
         "applicationCategory": {"Fútbol": "SportsApplication", "Productividad": "BusinessApplication",
                                 "Hogar": "LifestyleApplication", "Movilidad": "TravelApplication"}.get(a["category"], "WebApplication"),
         "operatingSystem": "Web, Android, iOS, Windows, macOS", "inLanguage": "es",
         "image": f"{DOMINIO}/img/{a['slug']}.png",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
         "publisher": {"@type": "Organization", "name": "Appsis SL", "url": DOMINIO + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Appsis360", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": a["name"], "item": f"{DOMINIO}/apps/{a['slug']}/"}]}]}
    return page(f"{a['name']} · {a['seo_title']} | Appsis360",
                f"{a['name']}: {a['tagline']} {a['description'][:110].rsplit(' ', 1)[0]}…",
                body, depth=2, path=f"apps/{a['slug']}/", ld=ld)


def build_soporte():
    rows = "".join(f'<li><a href="apps/{a["slug"]}/">{e(a["name"])}</a> · <a href="{a["url"]}">abrir</a></li>' for a in apps)
    body = f"""<section><div class="wrap doc">
<h1>Soporte</h1>
<p class="lead">¿Algo no funciona o tienes una sugerencia? Escríbenos y te respondemos lo antes posible.</p>
<p><a class="btn btn-dark" href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Para ayudarte más rápido, indícanos</h2>
<ul><li>Qué app usas y su versión (aparece en el pie de la app).</li><li>Tu dispositivo y navegador (por ejemplo, iPhone con Safari o Android con Chrome).</li><li>Qué estabas haciendo y qué ha pasado. Una captura de pantalla ayuda mucho.</li></ul>
<h2>Preguntas frecuentes</h2>
<p><b>¿Tengo que descargarla de una tienda?</b><br>No. Las apps se abren desde el navegador y se instalan desde él en el móvil o el ordenador.</p>
<p><b>¿Funcionan sin conexión?</b><br>Sí. Ábrelas una vez con conexión y después funcionan sin cobertura.</p>
<p><b>¿Puedo perder mis datos?</b><br>En las apps que guardan los datos en tu dispositivo, si borras los datos del navegador o desinstalas la app se borran también. Usa la opción de exportar o copia de seguridad de cada app de vez en cuando.</p>
<h2>Nuestras apps</h2>
<ul>{rows}</ul>
</div></section>"""
    return page("Soporte · Appsis360", "Contacto y ayuda para las apps de Appsis360.", body, current="soporte", path="soporte.html")


def build_privacidad():
    per_app = "".join(f"<li><b>{e(a['name'])}.</b> {e(DATOS.get(a['slug'], ''))}</li>" for a in apps)
    body = f"""<section><div class="wrap doc">
<h1>Política de privacidad</h1>
<p>Última actualización: {date.today().strftime('%d/%m/%Y')}</p>
<h2>Responsable</h2>
<p>{TITULAR['nombre']}{(', NIF ' + TITULAR['nif']) if TITULAR['nif'] else ''}{(', con domicilio en ' + TITULAR['domicilio']) if TITULAR['domicilio'] else ''}. Contacto: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Esta web</h2>
<p>appsis360.com no usa cookies, analítica ni publicidad. Nuestro proveedor de alojamiento (Cloudflare) puede registrar datos técnicos de la conexión, como la dirección IP, para servir la web y protegerla frente a ataques.</p>
<h2>Las apps</h2>
<p>Las apps de Appsis360 están diseñadas para guardar la mínima información posible. Así trata los datos cada una:</p>
<ul>{per_app}</ul>
<p>Cuando una app usa Supabase, los datos se alojan en servidores de la Unión Europea. Solo se usan para que la función que has activado funcione; no se venden ni se ceden a terceros ni se usan para publicidad.</p>
<h2>Base legal y conservación</h2>
<p>Tratamos los datos porque los necesitas para usar la función que activas (ejecución del servicio) y los conservamos mientras la uses. Los datos guardados solo en tu dispositivo puedes borrarlos tú en cualquier momento desde la app o borrando los datos del navegador.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Si crees que no hemos atendido bien tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
</div></section>"""
    return page("Política de privacidad · Appsis360", "Cómo tratan tus datos appsis360.com y las apps de Appsis360.", body, current="privacidad", path="privacidad.html")


def build_legal():
    body = f"""<section><div class="wrap doc">
<h1>Aviso legal</h1>
<h2>Titular</h2>
<p>En cumplimiento de la Ley 34/2002 de Servicios de la Sociedad de la Información (LSSI), se informa de que appsis360.com pertenece a:</p>
<ul><li>Titular: {TITULAR['nombre']}</li>{('<li>NIF: ' + TITULAR['nif'] + '</li>') if TITULAR['nif'] else ''}{('<li>Domicilio: ' + TITULAR['domicilio'] + '</li>') if TITULAR['domicilio'] else ''}<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Uso</h2>
<p>El acceso a esta web y a las apps es gratuito. Quien las usa se compromete a hacerlo de forma lícita y a no dañar su funcionamiento.</p>
<h2>Propiedad intelectual</h2>
<p>La marca Appsis360, los nombres de las apps, sus iconos y el diseño de esta web pertenecen a Appsis SL. El código de algunas apps se publica con licencia abierta; en ese caso se aplica la licencia indicada en su repositorio.</p>
<h2>Responsabilidad</h2>
<p>Las apps se ofrecen tal cual. Trabajamos para que funcionen bien, pero no podemos garantizar que no haya errores ni interrupciones. Te recomendamos exportar o hacer copia de tus datos de vez en cuando.</p>
<h2>Legislación</h2>
<p>Se aplica la legislación española.</p>
</div></section>"""
    return page("Aviso legal · Appsis360", "Aviso legal de Appsis360.", body, path="aviso-legal.html")


def build_404():
    body = """<section><div class="wrap" style="text-align:center;padding:40px 0">
<h1 style="font-size:64px;margin:0">404</h1><p class="lead" style="margin:10px auto 28px">Esta página no existe.</p>
<a class="btn btn-dark" href="/">Volver a Appsis360</a></div></section>"""
    return page("Página no encontrada · Appsis360", "Página no encontrada.", body)


def write(path, content):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)


write("index.html", build_index())
write("soporte.html", build_soporte())
write("privacidad.html", build_privacidad())
write("aviso-legal.html", build_legal())
write("404.html", build_404())
for a in apps:
    write(f"apps/{a['slug']}/index.html", build_app(a))
urls = ["", "soporte.html", "privacidad.html", "aviso-legal.html"] + [f"apps/{a['slug']}/" for a in apps]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{DOMINIO}/{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
print("Web generada:", len(apps), "apps")
