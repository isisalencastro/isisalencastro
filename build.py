"""Draw the images in this README.  python build.py Outfit[wght].ttf   (pip install fonttools)

The banner is a real punched card: every column is one character in the
Hollerith code that mainframes read. Text is converted to shapes, because
GitHub does not load fonts inside images. Black and white, thin lines, no effects.
"""

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).parent / "assets"
CARD = "ISIS ALENCASTRO / BACK-END / MAINFRAME MODERNIZATION / PYTHON / AI ENGINEERING"
INK, PAPER = "#000000", "#ffffff"
GREY = "#5c5c5c"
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


def svg(w, h, body, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'


def banner():
    w, h = 1200, 400
    b = f'<rect width="{w}" height="{h}" rx="10" fill="{INK}"/>'
    b += text("Isis Alencastro", 56, 128, 84, PAPER, 700, -2)[0]
    b += text("Back-end, mainframe modernization and AI engineering", 59, 180, 29, "#c8c8c8", 500)[0]
    # punched card: white card, black holes, with the cut corner of the original
    cx, cy, cw, ch = 56, 222, 1088, 134
    b += f'<path d="M{cx+18} {cy}H{cx+cw}V{cy+ch}H{cx}V{cy+18}Z" fill="{PAPER}"/>'
    rows, step = [12, 11, *range(10)], 13.2
    slots = holes = labels = ""
    for col in range(80):
        x = cx + 20 + col * step
        c = CARD[col] if col < len(CARD) else " "
        on = punches(c)
        if c != " ":
            labels += text(c, x + 3.5, cy + 19, 12, INK, 700, anchor="middle")[0]
        for r, row in enumerate(rows):
            y = cy + 27 + r * 8.3
            if row in on:
                holes += f'<rect x="{x:.1f}" y="{y:.1f}" width="7" height="6.6"/>'
            else:
                slots += f'<circle cx="{x + 3.5:.1f}" cy="{y + 3.3:.1f}" r=".8"/>'
    b += f'<g fill="#b4b4b4">{slots}</g>{labels}<g fill="{INK}">{holes}</g>'
    return svg(w, h, b, "Isis Alencastro. Back-end, mainframe modernization and AI engineering")


def art_farol():
    out = ""
    for i, (label, v) in enumerate([("Vector search", 56), ("Farol", 0)]):
        y = 50 + i * 46
        out += text(label, 36, y + 19, 23, INK, 700 if i else 500)[0]
        out += f'<rect x="210" y="{y}" width="{max(v * 5, 3)}" height="24" fill="{INK if i else "#8a8a8a"}"/>'
        out += text(f"{v}%", 210 + max(v * 5, 3) + 14, y + 21, 25, INK, 700)[0]
    return out + text("Trap questions where a misleading note won", 36, 168, 20, GREY, 500)[0]


def art_radar():
    out = ""
    for i, (label, v) in enumerate([("Found", 50), ("Unique", 37)]):
        y = 50 + i * 46
        out += text(label, 36, y + 19, 23, INK, 700 if i else 500)[0]
        out += f'<rect x="210" y="{y}" width="{v * 5.6:.0f}" height="24" fill="{INK if i else "#8a8a8a"}"/>'
        out += text(str(v), 210 + v * 5.6 + 14, y + 21, 25, INK, 700)[0]
    return out + text("Postings in one real run, three sources", 36, 168, 20, GREY, 500)[0]


def flow(left, mid, right, note):
    out = f'<path d="M180 86H222M378 86H420" stroke="{INK}" stroke-width="2"/>'
    for x, w, label, main in ((36, 144, left, 0), (222, 156, mid, 1), (420, 144, right, 0)):
        out += f'<rect x="{x}" y="56" width="{w}" height="60" rx="4" fill="{INK if main else PAPER}" stroke="{INK}" stroke-width="2"/>'
        out += text(label, x + w / 2, 94, 22, PAPER if main else INK, 700, anchor="middle")[0]
    return out + text(note, 36, 168, 20, GREY, 500)[0]


CARDS = {
    "farol": ("Farol", ["Local search for notes, weighted by how", "much each one can be trusted"], "Rust, SQLite, MCP", art_farol),
    "job-radar": ("Job Radar", ["Collects internship postings, scores them", "with an LLM and tracks applications"], "Python, FastAPI, SQLite, Claude API", art_radar),
    "ring-hub": ("RING Hub", ["Self-hosted personal hub that AI agents", "can read and act on"], "Node.js, MCP, PWA", lambda: flow("Phone", "RING Hub", "AI agents", "Data stays on your own computer")),
    "familyhub": ("FamilyHub", ["Household app on a home server, with", "live updates between devices"], "Node.js, SQLite, React", lambda: flow("Phones", "Server", "SQLite", "Every screen updates live")),
}


def card(title, lines, stack, art):
    b = f'<rect x="1" y="1" width="598" height="398" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' + art()
    b += f'<path d="M36 200H564" stroke="{INK}" stroke-width="1.5"/>'
    b += text(title, 36, 252, 38, INK, 700, -0.5)[0]
    for i, line in enumerate(lines):
        b += text(line, 36, 292 + i * 31, 25, INK, 500)[0]
    b += text(stack, 36, 368, 21, GREY, 500)[0]
    return svg(600, 400, b, f"{title}: {' '.join(lines)}")


if __name__ == "__main__":
    for weight in (500, 700):
        fonts[weight] = instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight})
    assert len(CARD) <= 80, "a card has 80 columns"
    (OUT / "banner.svg").write_text(banner())
    for slug, args in CARDS.items():
        (OUT / f"{slug}.svg").write_text(card(*args))
