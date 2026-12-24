"""Computed: hexagonal sheet of cells, virus gains one ring per 8 h; protection of all cells in reach begins 12 h or 36 h after the first infection."""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
BOLD = ' font-weight="bold"'


def start(w, h):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for k, c in (("i", INK), ("r", RED), ("b", BLUE)):
        s.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    return s


def text(x, y, s, a="", c=INK):
    o.append(f'<text x="{x}" y="{y}" fill="{c}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, f="none", a=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def circle(x, y, r, c=INK, f="none", a=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="1.5" {a}/>')


def rect(x, y, w, h, c=INK, f="none", a=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" {a}/>')


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


T = 8
RINGS = 5
DX, DY = 26, 22
o = start(680, 356)
H = "M0 -14L12 -7L12 7L0 14L-12 7L-12 -7z"
o.append(f'<defs><g id="v"><path d="{H}" fill="{RED}" stroke="{INK}"/>'
         '<path d="M-5 -5L5 5M5 -5L-5 5" stroke="#fff" stroke-width="2.5"/></g>'
         f'<g id="p"><path d="{H}" fill="#e3ecd9" stroke="{GREEN}"/>'
         f'<circle r="4" fill="none" stroke="{GREEN}" stroke-width="2"/></g></defs>')


def panel(cx, a):
    n = {"v": 0, "p": 0}
    for r in range(-RINGS, RINGS + 1):
        for q in range(-RINGS, RINGS + 1):
            ring = max(abs(q), abs(r), abs(q + r))
            if ring <= RINGS:
                k = "v" if ring * T < a else "p"
                n[k] += 1
                o.append(f'<use href="#{k}" x="{cx + DX * q + DX * r // 2}" y="{174 + DY * r}"/>')
    text(cx, 24, f"Protection begins at {a} h", MID + BOLD + ' font-size="14"')
    text(cx, 318, f'{n["v"]} cells infected', MID + BOLD, RED)


panel(170, 12)
panel(510, 36)
o.append('<use href="#v" x="150" y="340"/><use href="#p" x="390" y="340"/>')
text(170, 344, "infected before protection")
text(410, 344, "protected in time")
save()
