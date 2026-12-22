"""Draw the images in this README.  python build.py Outfit[wght].ttf   (pip install fonttools)

The banner is a real punched card: every column is one character in the
Hollerith code that mainframes read. Text is converted to shapes, because
GitHub does not load fonts inside images. Black ink on white paper, like the
portrait: grey is always a dot pattern, never a grey.
"""

import base64
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "assets"
CARD = "ISIS ALENCASTRO / BACK-END / MAINFRAME MODERNIZATION / PYTHON / AI ENGINEERING"
INK, PAPER = "#000000", "#ffffff"
DOTS = (
    '<defs><pattern id="d" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
    f'<circle cx="3.5" cy="3.5" r="2" fill="{INK}"/></pattern></defs>'
)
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


def frame(w, h):
    return f'{DOTS}<rect x="3" y="3" width="{w - 6}" height="{h - 6}" rx="26" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'


def banner():
    w, h = 1200, 640
    b = frame(w, h)
    b += '<circle cx="972" cy="212" r="168" fill="url(#d)"/>'
    portrait = base64.b64encode((OUT / "portrait.png").read_bytes()).decode()
    b += f'<image x="806" y="40" width="332" height="332" href="data:image/png;base64,{portrait}"/>'
    b += text("Isis", 56, 172, 142, INK, 800, -5)[0]
    b += text("Alencastro", 56, 298, 142, INK, 800, -5)[0]
    b += text("Back-end, mainframe modernization", 62, 362, 33, INK, 500)[0]
    b += text("and AI engineering", 62, 402, 33, INK, 500)[0]
    # punched card: ink card, paper holes, with the cut corner of the original
    cx, cy, cw, ch = 34, 432, 1132, 176
    b += f'<path d="M{cx+30} {cy}H{cx+cw-10}a10 10 0 0 1 10 10V{cy+ch-10}a10 10 0 0 1-10 10H{cx+10}a10 10 0 0 1-10-10V{cy+30}Z" fill="{INK}"/>'
    rows, step = [12, 11, *range(10)], 13.55
    slots, holes, labels = "", "", ""
    for col in range(80):
        x = cx + 26 + col * step
        c = CARD[col] if col < len(CARD) else " "
        on = punches(c)
        if c != " ":
            labels += text(c, x + 4, cy + 23, 14.5, PAPER, 700, anchor="middle")[0]
        col_holes = ""
        for r, row in enumerate(rows):
            y = cy + 32 + r * 11.4
            if row in on:
                col_holes += f'<rect x="{x:.1f}" y="{y:.1f}" width="8.5" height="9.5" rx="1.5"/>'
            else:
                slots += f'<circle cx="{x + 4.2:.1f}" cy="{y + 4.7:.1f}" r="1.1"/>'
        if col_holes:
            holes += f'<g style="animation-delay:{col * 0.045:.2f}s">{col_holes}</g>'
    b += f'<g fill="{PAPER}">{slots}</g>{labels}<g class="h" fill="{PAPER}">{holes}</g>'
    style = "<style>.h g{animation:r 9s ease-out infinite}@keyframes r{0%{opacity:.2}4%,100%{opacity:1}}@media(prefers-reduced-motion:reduce){.h g{animation:none}}</style>"
    return svg(w, h, b, "Isis Alencastro. Back-end, mainframe modernization and AI engineering", style)


def box(x, y, w, h, fill, r=9):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="4"/>'


def art_farol():
    out = ""
    for i, (label, v) in enumerate([("vector search", 56), ("Farol", 0)]):
        y = 50 + i * 58
        width = max(v * 4, 10)
        out += box(250, y, width, 36, INK if i else "url(#d)")
        out += text(label, 40, y + 27, 27, INK, 700 if i else 500)[0]
        out += text(f"{v}%", 250 + width + 14, y + 29, 32, INK, 800)[0]
    return out + text("trap questions where a misleading note won", 40, 196, 23, INK, 500)[0]


def art_radar():
    out = ""
    for i in range(50):
        x, y = 48 + i % 10 * 26, 52 + i // 10 * 26
        fill = INK if i < 37 else PAPER
        out += f'<circle cx="{x}" cy="{y}" r="8.5" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
    out += text("50 found", 342, 92, 34, INK, 500)[0] + text("37 unique", 342, 142, 46, INK, 800)[0]
    return out + text("one real test run, three sources", 40, 200, 23, INK, 500)[0]


def nodes(left, mid, right, note):
    out = ""
    for x1, x2 in ((180, 222), (378, 420)):
        out += f'<path d="M{x1} 96H{x2}" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 10"/>'
    for x, label, main in ((40, left, 0), (222, mid, 1), (420, right, 0)):
        w = 156 if main else 140
        out += box(x, 58, w, 76, INK if main else PAPER, 18)
        out += text(label, x + w / 2, 105, 26, PAPER if main else INK, 700, anchor="middle")[0]
    return out + text(note, 40, 196, 23, INK, 500)[0]


CARDS = {
    "farol": ("Farol", ["Search that knows which", "notes can be trusted"], "Rust · SQLite · MCP", art_farol),
    "job-radar": ("Job Radar", ["Collects job postings and", "asks an LLM to score them"], "Python · FastAPI · Claude API", art_radar),
    "ring-hub": ("RING Hub", ["A personal hub that AI", "agents can read and use"], "Node.js · MCP · PWA", lambda: nodes("phone", "RING Hub", "agents", "your data stays on your computer")),
    "familyhub": ("FamilyHub", ["The household, on a", "server at home"], "Node.js · SQLite · React", lambda: nodes("phones", "server", "SQLite", "every screen updates live")),
}


def card(title, lines, stack, art):
    b = frame(600, 474) + art()
    b += f'<rect x="3" y="226" width="594" height="12" fill="url(#d)"/><path d="M3 226H597M3 238H597" stroke="{INK}" stroke-width="4"/>'
    b += text(title, 40, 302, 54, INK, 800, -1)[0]
    for i, line in enumerate(lines):
        b += text(line, 40, 346 + i * 35, 29, INK, 500)[0]
    end = text(stack, 56, 0, 23, INK, 700)[1]
    b += f'<rect x="38" y="402" width="{end - 56 + 36:.0f}" height="42" rx="21" fill="{INK}"/>'
    b += text(stack, 56, 431, 23, PAPER, 700)[0]
    return svg(600, 474, b, f"{title}: {' '.join(lines)}")


if __name__ == "__main__":
    for weight in (500, 700, 800):
        fonts[weight] = instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight})
    assert len(CARD) <= 80, "a card has 80 columns"
    (OUT / "banner.svg").write_text(banner())
    for slug, args in CARDS.items():
        (OUT / f"{slug}.svg").write_text(card(*args))
