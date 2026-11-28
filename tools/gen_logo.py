"""Erzeugt die gamesKN-Logo-Varianten als SVG mit Vektorpfaden (unabhängig von installierten Schriften).

Festgelegt: Variante A (28.11.2026). Grundlage ist das bisherige Logo (Discord-Server-Icon): schräg gestelltes "games" über großem "kn".
Schrift: Rubik (SIL OFL), Glyphen werden per fontTools in Pfade umgewandelt.

Aufruf (fontTools nötig, .woff-Dateien von @fontsource/rubik):
    python3 tools/gen_logo.py <rubik-500.woff> <rubik-800.woff> assets
Ausgabe: logo-<variante>-<dark|light>.svg, logo-<variante>-inline.svg.txt (mit CSS-Klassen für die Website)
"""
import math
import sys
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

f500, f800, outdir = TTFont(sys.argv[1]), TTFont(sys.argv[2]), pathlib.Path(sys.argv[3])
outdir.mkdir(parents=True, exist_ok=True)

COLORS = {
    "dark": {"lake": "#3b6fc4", "bg": "#14162e", "games": "#f4f3ff", "kn": "#5ae8ad", "acc": "#ffc94a", "acc2": "#ff8aa5"},
    "light": {"lake": "#3b8fd8", "bg": "#fdf9f1", "games": "#1a1730", "kn": "#0c6e48", "acc": "#ffc94a", "acc2": "#b02a55"},
}


def text_path(font, text, size, x, y, tracking=0.0, angle=0.0):
    """Pfad für text mit Grundlinie (x, y), gedreht um angle Grad um (x, y). Gibt (d, breite) zurück."""
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    upm = font["head"].unitsPerEm
    s = size / upm
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)
    pen = SVGPathPen(gs)
    cx = 0.0
    for ch in text:
        g = cmap[ord(ch)]
        # Glyph-Koordinaten (u, v) -> lokal (cx + u*s, -v*s) -> gedreht -> verschoben
        m = (s * ca, s * sa, s * sa, -s * ca, x + cx * ca, y + cx * sa)
        gs[g].draw(TransformPen(pen, m))
        cx += hmtx[g][0] * s + tracking * size
    return pen.getCommands(), cx - tracking * size


def pixel_kn(x, y, cell):
    k = ["#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."]
    n = [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"]
    d = []
    for r in range(7):
        for c, row in ((0, k[r]), (6, n[r])):
            for i, ch in enumerate(row):
                if ch == "#":
                    d.append(f"M{x + (c + i) * cell} {y + r * cell}h{cell}v{cell}h-{cell}z")
    return "".join(d), 11 * cell, 7 * cell


def svg(viewbox, body, title="gamesKN"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


def games_layer(d, stroke, fill, width):
    # Kontur in Hintergrundfarbe trennt "games" sauber vom "kn" darunter
    return (f'<path d="{d}" fill="{stroke}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{fill}"/>')


variants = {}

# A – Klassik: Komposition des Originals, frische Farben, Rubik
kn_a, kn_w = text_path(f800, "kn", 150, 70, 150, tracking=-0.03)
games_a, _ = text_path(f500, "games", 62, 6, 74, tracking=0.0, angle=-9)
variants["a"] = ("0 0 262 160", lambda c: f'<path d="{kn_a}" fill="{c["kn"]}"/>' + games_layer(games_a, c["bg"], c["games"], 10))

# Quadratische Icon-Fassung von A (Discord-Server-Icon, Favicon): A mittig auf Hintergrundfläche.
# Discord schneidet kreisrund zu -> Inhalt mit Rand, damit nichts abgeschnitten wird.
def square(c, rx=0):
    a = variants["a"][1](c)
    return (f'<rect width="256" height="256" rx="{rx}" fill="{c["bg"]}"/>'
            f'<g transform="translate(24 52) scale(.8)">{a}</g>')


variants["icon"] = ("0 0 256 256", square)
variants["favicon"] = ("0 0 256 256", lambda c: square(c, rx=48))

for name, (vb, body) in variants.items():
    for mode, c in COLORS.items():
        (outdir / f"logo-{name}-{mode}.svg").write_text(svg(vb, body(c)))
    # Inline-Fassung für die Website: Farben über CSS-Variablen
    css = {"lake": "var(--lake)", "bg": "var(--bg)", "games": "var(--logo-games)", "kn": "var(--logo-kn)",
           "acc": "var(--accent-2)", "acc2": "var(--accent-3)"}
    inline = svg(vb, body(css)).replace('xmlns="http://www.w3.org/2000/svg" ', 'class="logo" ')
    (outdir / f"logo-{name}-inline.svg.txt").write_text(inline)
print("ok", ", ".join(variants))
