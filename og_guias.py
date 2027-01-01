#!/usr/bin/env python3
"""Imagen para compartir (1200x630) de las páginas temáticas y artículos que aún no la tienen.

Uso:  python3 og_guias.py            (solo crea las de la temática de series y pelis)
      python3 og_guias.py <tema>...  (claves de CATS en contenido.py)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
from og_apps import W, H, BG, INK, MUTED, ACCENT, font, hex_rgb, wrap
from contenido import BLOG, CATS, TEMAS

PAG = {k: (n, p) for k, n, p in CATS}


def make(titulo, etiqueta, color, icono, pie, out):
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse([700, -340, 1560, 380], fill=hex_rgb(color))
    img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(140)), 0.6)
    d = ImageDraw.Draw(img)
    mono = font("DejaVuSansMono.ttf", 26)
    ic = Image.open(f"public/img/{icono}.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
    img.paste(ic, (80, 70), ic)
    d.text((200, 103), etiqueta.lower(), font=mono, fill=ACCENT)
    for tam in (66, 58, 50):
        f = font("Inter-ExtraBold.otf", tam)
        ls = wrap(d, titulo, f, W - 160)
        if len(ls) * tam * 1.2 <= 330:
            break
    y = 210
    for ln in ls:
        d.text((80, y), ln, font=f, fill=INK)
        y += int(tam * 1.2)
    d.text((80, H - 74), pie, font=mono, fill=MUTED)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)
    print("ok", out)


if __name__ == "__main__":
    for t in sys.argv[1:] or ["series-y-pelis"]:
        nombre, pag = PAG[t]
        color = TEMAS[pag]["color"] if pag else "#0b5d3b"
        if pag:
            make(TEMAS[pag]["h1"].replace("<em>", "").replace("</em>", ""), nombre, color, TEMAS[pag]["apps"][0], f"appsis360.com/{pag}", f"public/img/og/{pag}.png")
        for b in BLOG:
            if b["tema"] == t:
                make(b["titulo"], "Blog · " + nombre, color, b["apps"][0], "appsis360.com/blog", f"public/img/og/blog/{b['slug']}.png")
