# Appsis360 · web del marketplace

Web de [appsis360.com](https://appsis360.com): portada, catálogo de apps, una ficha por app, soporte, privacidad y aviso legal.
Es una web estática (HTML + CSS), sin dependencias ni paso de compilación en el servidor.

## Añadir o cambiar una app

1. Edita `apps.json` (nombre, categoría, color, dirección, textos).
2. Pon su icono cuadrado en `img/<slug>.png`.
3. Si cambia cómo trata los datos, actualiza `DATOS` en `build.py`.
4. Ejecuta `python3 build.py` y sube los cambios. Cloudflare Pages publica solo.

## Publicar en Cloudflare Pages

Workers & Pages → Create → Pages → Connect to Git → este repositorio.
- Framework preset: **None**
- Build command: *(vacío)*
- Build output directory: `/`

Después, en **Custom domains**, añade `appsis360.com` y `www.appsis360.com`.

## Antes de publicar

Rellena los datos del titular (`TITULAR` en `build.py`) y vuelve a ejecutar `python3 build.py`.
