"""Draw the images in this README.  python build.py Outfit[wght].ttf   (pip install fonttools)

The banner is a real punched card: every column is one character in the
Hollerith code that mainframes read. Text is converted to shapes, because
GitHub does not load fonts inside images. Black and white, thin lines, no effects.
"""

import re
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


def drawn(kind):
    """SQL, COBOL and the mainframe have no logo of their own: simple 24 x 24 drawings."""
    line = f'fill="none" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"'
    if kind == "sql":
        return f'<g {line}><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></g>'
    if kind == "cobol":  # the word, punched in a card
        holes = "".join(f'<rect x="{3.6 + i * 3.7:.1f}" y="{7.2 + (12, 11, *range(10)).index(r) * 1.05:.1f}" width="1.9" height="1"/>' for i, c in enumerate("COBOL") for r in punches(c))
        return f'<path {line} d="M4 4H23V20.5H1V7Z"/><g fill="{INK}">{holes}</g>'
    return f'<g {line}><rect x="3" y="1.5" width="8.5" height="21"/><rect x="12.5" y="1.5" width="8.5" height="21"/><path d="M5.5 6H9M5.5 9H9M15 6h3.5M15 9h3.5M15 12h3.5"/></g>'


STACK = {
    "languages": ("Languages", [("python", "Python"), ("sql", "SQL"), ("javascript", "JavaScript")]),
    "backend": ("Back-end and data", [("fastapi", "FastAPI"), ("nodedotjs", "Node.js"), ("postgresql", "PostgreSQL"), ("sqlite", "SQLite"), ("supabase", "Supabase")]),
    "ai": ("AI and automation", [("claude", "Claude"), ("openai", "GPT-4"), ("modelcontextprotocol", "MCP"), ("n8n", "n8n"), ("whatsapp", "WhatsApp")]),
    "mainframe": ("Mainframe, learning now", [("cobol", "COBOL"), ("mainframe", "Mainframe")]),
    "frontend": ("Front-end", [("html5", "HTML"), ("css", "CSS"), ("react", "React")]),
    "tools": ("Tools", [("git", "Git"), ("github", "GitHub"), ("linux", "Linux"), ("vercel", "Vercel")]),
}


def stack(title, items):
    b = f'<rect x="1" y="1" width="598" height="218" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
    b += text(title, 36, 50, 26, INK, 700)[0] + f'<path d="M36 70H564" stroke="{INK}" stroke-width="1.5"/>'
    for i, (slug, label) in enumerate(items):
        x, file = 84 + i * 108, Path(__file__).parent / "icons" / f"{slug}.svg"
        icon = f'<path fill="{INK}" d="{re.search(r'<path d="([^"]+)"', file.read_text())[1]}"/>' if file.exists() else drawn(slug)
        b += f'<g transform="translate({x - 26} 96) scale({52 / 24:.4f})">{icon}</g>'
        b += text(label, x, 186, 20, INK, 500, anchor="middle")[0]
    return svg(600, 220, b, f"{title}: {', '.join(label for _, label in items)}")


if __name__ == "__main__":
    for weight in (500, 700):
        fonts[weight] = instantiateVariableFont(TTFont(sys.argv[1]), {"wght": weight})
    assert len(CARD) <= 80, "a card has 80 columns"
    (OUT / "banner.svg").write_text(banner())
    for slug, args in CARDS.items():
        (OUT / f"{slug}.svg").write_text(card(*args))
    for slug, args in STACK.items():
        (OUT / f"stack-{slug}.svg").write_text(stack(*args))
