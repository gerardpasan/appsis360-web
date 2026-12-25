#!/usr/bin/env python3
"""Genera la imagen para compartir (1200x630) de cada app en public/img/og/<slug>.png.

Es la vista previa que sale al compartir la ficha por WhatsApp o en redes.
Uso:  python3 og_apps.py   (necesita Pillow y las fuentes Inter y DejaVu Sans Mono)
Vuelve a ejecutarlo si cambia el nombre, el lema, la categoría o el icono de una app.
"""
import json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
BG = (7, 8, 10)
INK = (231, 234, 238)
MUTED = (152, 161, 173)
ACCENT = (45, 212, 191)
FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu"]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise SystemExit(f"Falta la fuente {name}")


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def make(a, out):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=(16, 18, 21))
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=(16, 18, 21))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse([760, -320, 1500, 300], fill=hex_rgb(a["color"]))
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    img = Image.blend(img, Image.composite(glow, img, Image.new("L", (W, H), 150)), 0.55)
    d = ImageDraw.Draw(img)

    icon = Image.open(f"public/img/{a['slug']}.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
    img.paste(icon, (80, 96), icon)
    f_name = font("Inter-ExtraBold.otf", 78)
    d.text((262, 120), a["name"], font=f_name, fill=INK)
    f_cat = font("DejaVuSansMono.ttf", 24)
    d.text((266, 214), a["category"].lower(), font=f_cat, fill=ACCENT)

    f_tag = font("Inter-Bold.otf", 50)
    lines = wrap(d, a["tagline"], f_tag, W - 160)[:3]
    y = 300
    for ln in lines:
        d.text((80, y), ln, font=f_tag, fill=INK)
        y += 64
    d.text((80, H - 74), "appsis360.com/apps/" + a["slug"], font=f_cat, fill=MUTED)
    img.save(out)


if __name__ == "__main__":
    apps = json.load(open("apps.json", encoding="utf-8"))
    os.makedirs("public/img/og", exist_ok=True)
    for a in apps:
        make(a, f"public/img/og/{a['slug']}.png")
        print("ok", a["slug"])
