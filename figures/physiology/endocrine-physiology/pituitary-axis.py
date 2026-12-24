"""Physiology — the hypothalamic–pituitary axis.

Left: hypothalamus, anterior pituitary, target gland and the feedback arrows.
Right: steady states of the model T = g P + E, P = h / T, computed below.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H = 366
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 {H}" width="680" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs>' + "".join(
         f'<marker id="{n}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
         f'orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="{c}"/></marker>'
         for n, c in (("a", INK), ("r", RED), ("b", BLUE), ("g", GREEN))) + '</defs>',
     f'<rect width="680" height="{H}" fill="#fff"/>']


def t(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" fill="{c}" {extra}>{s}</text>')


def p(d, c=INK, w=1.5, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')


def ar(d, m="a", w=2, extra=""):
    col = {"a": INK, "r": RED, "b": BLUE, "g": GREEN}[m]
    p(d, col, w, f'marker-end="url(#{m})" {extra}')


def box(x, y, w, h, c, lines, fill="#fff"):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    for i, s in enumerate(lines):
        t(x + w / 2, y + h / 2 + 4 + 16 * (i - (len(lines) - 1) / 2), s, "middle", INK,
          'font-weight="bold"' if i == 0 else "")


B = 'font-weight="bold"'
# left: the three levels
t(20, 24, "Three levels, one loop", extra=B)
box(70, 42, 170, 44, GREEN, ["Hypothalamus", "nerve cells"])
box(70, 146, 170, 44, BLUE, ["Anterior pituitary", "gland cells"])
box(70, 250, 170, 44, OCHRE, ["Target gland", "thyroid, cortex, gonad"])
ar("M155 86 V143", "g")
t(148, 112, "releasing hormone,", "end")
t(148, 127, "portal vessels", "end")
ar("M155 190 V247", "b")
t(148, 216, "tropic hormone,", "end")
t(148, 231, "general blood", "end")
ar("M155 294 V338")
t(155, 354, "gland hormone, to its target cells", "middle")
p("M155 314 H286 V64", RED, 2, 'stroke-dasharray="6 4"')
ar("M286 64 H243", "r", 2, 'stroke-dasharray="6 4"')
ar("M286 168 H243", "r", 2, 'stroke-dasharray="6 4"')
t(257, 57, "&#8722;", c=RED, extra='font-weight="bold" font-size="16"')
t(257, 161, "&#8722;", c=RED, extra='font-weight="bold" font-size="16"')
t(278, 250, "feedback", "middle", RED, 'transform="rotate(-90 278 250)" dy="-4"')

# right: steady states of P = h/T (pituitary) and T = gP (+E) (gland)
X, Y = lambda T: 370 + 120 * T, lambda P: 320 - 110 * P
t(330, 24, "Where the loop settles (model)", extra=B)
ar(f"M370 320 H668", w=1.5)
ar(f"M370 320 V44", w=1.5)
for v in (0.5, 1, 2):
    p(f"M{X(v):.0f} 320 v5")
    t(X(v), 338, f"{v:g}", "middle")
    p(f"M370 {Y(v):.0f} h-5")
    t(362, Y(v) + 4, f"{v:g}", "end")
t(668, 356, "gland hormone T (normal = 1)", "end")
t(330, 42, "tropic hormone P")


def curve(h, extra=""):
    pts = [T / 100 for T in range(int(h / 2.35 * 100) + 1, 236, 4)]
    p("M" + " L".join(f"{X(T):.0f} {Y(h / T):.0f}" for T in pts), BLUE, 2, extra)


def line(g, E=0, extra=""):
    top = min(2.35, (2.35 - E) / g)
    p(f"M{X(E):.0f} {Y(0):.0f} L{X(E + g * top):.0f} {Y(top):.0f}", OCHRE, 2, extra)


curve(1)
curve(0.25, 'stroke-dasharray="6 4"')
line(1)
line(0.25, extra='stroke-dasharray="6 4"')


def settle(g, h, E=0):
    T = (E + (E * E + 4 * g * h) ** 0.5) / 2
    return T, h / T


for n, a in (("1", (1, 1)), ("2", (0.25, 1)), ("3", (1, 0.25)), ("4", (1, 1, 1.5))):
    T, P = settle(*a)
    o.append(f'<circle cx="{X(T):.0f}" cy="{Y(P):.0f}" r="9" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    t(X(T), Y(P) + 4, n, "middle", RED, B)
for i, s in enumerate(("1 normal", "2 gland fails", "3 pituitary fails", "4 hormone added")):
    t(464, 66 + 17 * i, s, c=RED)
t(652, 290, "pituitary", "end", BLUE)
t(588, 146, "gland", c=OCHRE)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
