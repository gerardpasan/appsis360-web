# Appsis360 · web del marketplace

Web de [appsis360.com](https://appsis360.com): portada, catálogo de apps, una ficha por app, soporte, privacidad y aviso legal.
Es una web estática (HTML + CSS), sin dependencias ni paso de compilación en el servidor.

## Estructura

- `build.py` + `apps.json`: generan las páginas en `public/`.
- `public/`: la web que se publica (HTML, CSS e imágenes).
- `src/worker.js`: Worker de Cloudflare. Sirve `public/` y recibe el formulario de ideas (`POST /api/ideas`), que envía por email.
- `wrangler.jsonc`: configuración del Worker.

## Añadir o cambiar una app

1. Edita `apps.json` (nombre, categoría, color, dirección, textos).
2. Pon su icono cuadrado en `public/img/<slug>.png`.
3. Si cambia cómo trata los datos, actualiza `DATOS` en `build.py`.
4. Si cambian el nombre, el lema, la categoría o el icono, ejecuta `python3 og_apps.py` para regenerar su imagen para compartir (`public/img/og/<slug>.png`, necesita Pillow).
5. Ejecuta `python3 build.py` y sube los cambios. Cloudflare publica solo.

Las preguntas frecuentes de cada ficha están en `faq` dentro de `apps.json`: se muestran en la ficha y van también como datos estructurados para Google.

## Formulario de ideas

Necesita, una sola vez:
1. Email Routing activo en appsis360.com y tu email verificado en **Destination addresses**.
2. En Workers & Pages → appsis360-web → Settings → Variables and Secrets, un secreto `DESTINO` con tu email.

Antispam: campo oculto, tiempo mínimo de 3 s y comprobación del origen.
