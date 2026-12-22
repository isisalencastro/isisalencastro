"""Draw the images in this README.  python build.py Outfit[wght].ttf   (pip install fonttools)

The banner is a real punched card: every column is one character in the
Hollerith code that mainframes read. Text is converted to shapes, because
GitHub does not load fonts inside images.
"""

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "assets"
CARD = "ISIS ALENCASTRO / BACK-END / MAINFRAME MODERNIZATION / PYTHON / AI ENGINEERING"
THEMES = {
    "light": dict(bg="#eef4ff", bg2="#d9e6ff", card="#ffffff", line="#c9d8f5", ink="#0f172a", soft="#475569", blue="#2563eb", slot="#dfe8fa", dim="#b6c7e8"),
    "dark": dict(bg="#0b1326", bg2="#14244a", card="#101b35", line="#26396a", ink="#f8fafc", soft="#a9b8d4", blue="#5b8dff", slot="#1b2a50", dim="#33487c"),
}
fonts = {}


def text(s, x, y, size, color, weight=400, track=0.0, anchor="start"):
    font = fonts[weight]
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(glyphs[n].width * k + track for n in names) - track
    x -= width * {"start": 0, "middle": 0.5, "end": 1}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        glyphs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += glyphs[n].width * k + track
    return f'<path fill="{color}" d="{pen.getCommands()}"/>', x


def punches(c):
    """Rows punched for a character: 12, 11, 0, 1 ... 9."""
    if c == " ":
        return []
    if c == "-":
        return [11]
    if c == "/":
        return [0, 1]
    if c.isdigit():
        return [int(c)]
    i = ord(c) - 65
    return [12, i + 1] if i < 9 else [11, i - 8] if i < 18 else [0, i - 16]


def svg(w, h, body, title, style=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title>{style}{body}</svg>\n'


def banner(t):
    w, h = 1200, 520
    b = f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t["bg"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient></defs>'
    b += f'<rect width="{w}" height="{h}" rx="28" fill="url(#g)"/>'
    name, x = text("Isis Alencastro", 56, 150, 116, t["ink"], 700, -3)
    b += name + text(".", x - 1, 150, 116, t["blue"], 700)[0]
    b += text("Back-end, mainframe modernization and AI engineering", 60, 208, 35, t["soft"])[0]
    # card, with the cut corner of the original
    cx, cy, cw, ch = 40, 250, 1120, 236
    b += f'<path d="M{cx+34} {cy}H{cx+cw-12}a12 12 0 0 1 12 12V{cy+ch-12}a12 12 0 0 1-12 12H{cx+12}a12 12 0 0 1-12-12V{cy+34}Z" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
    rows, step = [12, 11, *range(10)], 13.4
    slots, holes, labels = "", "", ""
    for col in range(80):
        x = cx + 25 + col * step
        c = CARD[col] if col < len(CARD) else " "
        on = punches(c)
        if c != " ":
            labels += text(c, x + 4, cy + 27, 14.5, t["ink"], 600, anchor="middle")[0]
        col_holes = ""
        for r, row in enumerate(rows):
            y = cy + 40 + r * 15.3
            if row in on:
                col_holes += f'<rect x="{x:.1f}" y="{y:.1f}" width="8" height="12" rx="2"/>'
            else:
                slots += f'<rect x="{x:.1f}" y="{y:.1f}" width="8" height="12" rx="2"/>'
        if col_holes:
            holes += f'<g style="animation-delay:{col * 0.045:.2f}s">{col_holes}</g>'
    b += f'<g fill="{t["slot"]}">{slots}</g>{labels}<g class="h" fill="{t["blue"]}">{holes}</g>'
    style = "<style>.h g{animation:r 9s ease-out infinite}@keyframes r{0%{opacity:.25}4%,100%{opacity:1}}@media(prefers-reduced-motion:reduce){.h g{animation:none}}</style>"
    return svg(w, h, b, "Isis Alencastro. Back-end, mainframe modernization and AI engineering", style)


def art_farol(t):
    out = ""
    for i, (label, v) in enumerate([("vector search", 56), ("Farol", 0)]):
        y = 58 + i * 58
        c = t["blue"] if i else t["dim"]
        out += f'<rect x="250" y="{y}" width="{max(v * 4, 6)}" height="34" rx="7" fill="{c}"/>'
        out += text(label, 40, y + 26, 27, t["ink"] if i else t["soft"], 600 if i else 400)[0]
        out += text(f"{v}%", 250 + max(v * 4, 6) + 14, y + 27, 30, t["ink"], 700)[0]
    return out + text("trap questions where a misleading note won", 40, 200, 22, t["soft"])[0]


def art_radar(t):
    out = ""
    for i in range(50):
        x, y = 44 + i % 10 * 24, 52 + i // 10 * 26
        out += f'<circle cx="{x}" cy="{y}" r="8" fill="{t["blue"] if i < 37 else t["dim"]}"/>'
    out += text("50 found", 330, 96, 34, t["soft"])[0] + text("37 unique", 330, 142, 42, t["ink"], 700)[0]
    return out + text("one real test run, three sources", 40, 200, 22, t["soft"])[0]


def nodes(t, left, mid, right, note):
    out = ""
    for x1, x2 in ((180, 222), (378, 420)):
        out += f'<path d="M{x1} 104H{x2}" stroke="{t["blue"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 10"/>'
    for x, label, main in ((40, left, 0), (222, mid, 1), (420, right, 0)):
        w = 156 if main else 140
        out += f'<rect x="{x}" y="68" width="{w}" height="72" rx="16" fill="{t["blue"] if main else t["slot"]}"/>'
        out += text(label, x + w / 2, 113, 25, ("#ffffff" if t is THEMES["light"] else "#0b1326") if main else t["ink"], 600, anchor="middle")[0]
    return out + text(note, 40, 200, 22, t["soft"])[0]


CARDS = {
    "farol": ("Farol", ["Search that knows which", "notes can be trusted"], "Rust · SQLite · MCP", art_farol),
    "job-radar": ("Job Radar", ["Collects job postings and", "asks an LLM to score them"], "Python · FastAPI · Claude API", art_radar),
    "ring-hub": ("RING Hub", ["A personal hub that AI", "agents can read and use"], "Node.js · MCP · PWA", lambda t: nodes(t, "phone", "RING Hub", "agents", "your data stays on your computer")),
    "familyhub": ("FamilyHub", ["The household, on a", "server at home"], "Node.js · SQLite · React", lambda t: nodes(t, "phones", "server", "SQLite", "every screen updates live")),
}


def card(t, title, lines, stack, art):
    b = f'<rect x="1.5" y="1.5" width="597" height="457" rx="24" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="2"/>'
    b += f'<path d="M1.5 228V25.500a24 24 0 0 1 24-24H574.500a24 24 0 0 1 24 24V228Z" fill="{t["bg"]}"/>' + art(t)
    name, x = text(title, 40, 292, 50, t["ink"], 700, -1)
    b += name + text(".", x, 292, 50, t["blue"], 700)[0]
    for i, line in enumerate(lines):
        b += text(line, 40, 338 + i * 36, 29, t["soft"])[0]
    return svg(600, 474, b + text(stack, 40, 428, 24, t["blue"], 600)[0], f"{title}: {' '.join(lines)}")


if __name__ == "__main__":
    for weight in (400, 600, 700):
        fonts[weight] = instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight})
    OUT.mkdir(exist_ok=True)
    assert len(CARD) <= 80, "a card has 80 columns"
    for theme, t in THEMES.items():
        (OUT / f"banner-{theme}.svg").write_text(banner(t))
        for slug, args in CARDS.items():
            (OUT / f"{slug}-{theme}.svg").write_text(card(t, *args))
