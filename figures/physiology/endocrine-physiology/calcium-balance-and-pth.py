"""Physiology — regulation of calcium and phosphate.

Left: daily calcium fluxes with the hormones that adjust them.
Right: PTH secretion as a Hill curve; half-point 1.05 mmol/L and exponent 15 are assumed.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H = 346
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
S = 'font-size="11"'
t(16, 22, "Calcium moved in a day (mmol, adult in balance)", extra=B)
box(150, 130, 130, 62, INK, ["Body fluid", "outside cells:", "about 22"], "#f4f1ea")
box(16, 138, 84, 46, GREEN, ["Gut", "eaten: 25"])
box(150, 42, 130, 40, OCHRE, ["Bone", "about 25 000"])
box(150, 256, 130, 40, BLUE, ["Kidney", "filters 250"])
ar("M100 154 H147", "g")
t(124, 146, "+5", "middle", extra=B)
ar("M190 82 V127")
t(184, 109, "5&#8211;10", "end", extra=B)
ar("M240 127 V85")
t(246, 109, "5&#8211;10", extra=B)
ar("M190 192 V253", "b")
t(184, 226, "250", "end", extra=B)
ar("M240 256 V195", "b")
t(246, 226, "245", extra=B)
ar("M58 184 V312")
t(58, 328, "stool 20", "middle")
ar("M215 296 V312")
t(215, 328, "urine 5", "middle")
# hormones
t(16, 104, "calcitriol &#8593;", c=GREEN, extra=B)
t(16, 119, "absorption", c=GREEN, extra=S)
t(143, 56, "PTH &#8593;", "end", RED, B)
t(143, 71, "release", "end", RED, S)
t(290, 226, "PTH &#8593;", c=RED, extra=B)
t(290, 241, "return", c=RED, extra=S)

# right: PTH against ionised calcium, Hill curve with assumed steepness
HALF, N = 1.05, 15
f = lambda c: 100 / (1 + (c / HALF) ** N)
X = lambda c: 420 + 380 * (c - 0.8)
Y = lambda v: 300 - 2.2 * v
t(372, 22, "PTH against calcium (model)", extra=B)
t(372, 42, "PTH, % of maximum")
o.append(f'<rect x="{X(1.1):.0f}" y="{Y(100):.0f}" width="{X(1.3) - X(1.1):.0f}" height="220" fill="{GREEN}" opacity="0.18"/>')
t(X(1.2), 74, "usual range", "middle", GREEN, S)
ar("M420 300 H672", w=1.5)
ar("M420 300 V52", w=1.5)
for c in (0.8, 1.0, 1.2, 1.4):
    p(f"M{X(c):.0f} 300 v5")
    t(X(c), 318, f"{c:.1f}", "middle")
for v in (0, 50, 100):
    p(f"M420 {Y(v):.0f} h-5")
    t(412, Y(v) + 4, v, "end")
t(664, 338, "ionised calcium, mmol/L", "end")
p("M" + " L".join(f"{X(c / 100):.0f} {Y(f(c / 100)):.0f}" for c in range(80, 143, 2)), RED, 2.5)
for c in (1.1, 1.2):
    o.append(f'<circle cx="{X(c):.0f}" cy="{Y(f(c)):.0f}" r="5" fill="{RED}"/>')
    t(X(c) + 9, Y(f(c)) - 5, f"{f(c):.0f} %", c=RED, extra=B)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
