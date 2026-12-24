"""Physiology — thyroid hormones.

Top: making, storing and releasing T4 and T3 in a thyroid follicle.
Bottom: removal of one iodine atom activates or inactivates T4.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H = 372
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
o.append(f'<rect x="20" y="36" width="130" height="224" fill="#f6e9e6"/>')
o.append(f'<rect x="150" y="36" width="290" height="224" fill="#eef3e9" stroke="{GREEN}" stroke-width="2"/>')
o.append(f'<rect x="440" y="36" width="220" height="224" fill="#f7efe0"/>')
for x, s, c in ((85, "Blood", RED), (295, "Thyroid cell", GREEN), (550, "Colloid (store)", OCHRE)):
    t(x, 26, s, "middle", c, B)


def num(x, y, n):
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>')
    t(x, y + 4, n, "middle", "#fff", 'font-weight="bold" font-size="11"')


# iodide in and across
num(38, 62, 1)
t(52, 66, "iodide, sodium")
ar("M70 80 H200", "b")
o.append(f'<circle cx="150" cy="80" r="9" fill="{BLUE}"/>')
t(165, 100, "NIS", c=BLUE)
t(228, 84, "iodide", "middle")
ar("M254 80 H462", "b")
num(456, 60, 2)
t(470, 64, "oxidised by TPO + H&#8322;O&#8322;")
t(470, 85, "iodide becomes reactive")
# thyroglobulin
t(228, 134, "thyroglobulin", "middle")
ar("M276 130 H462", "g")
num(456, 112, 3)
t(470, 116, "iodine put on tyrosines")
t(470, 134, "MIT (1 I), DIT (2 I)")
ar("M550 142 V160")
num(456, 174, 4)
t(470, 178, "pairs join, still on protein")
t(470, 196, "DIT + DIT = T4")
t(470, 212, "MIT + DIT = T3")
# release
ar("M462 232 H372", "r")
num(456, 250, 5)
t(470, 254, "swallowed by the cell")
o.append(f'<circle cx="335" cy="222" r="33" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
t(335, 219, "protein", "middle", extra='font-size="11"')
t(335, 233, "digested", "middle", extra='font-size="11"')
ar("M300 228 H92", "r")
t(225, 220, "T4, some T3", "middle", RED)
t(28, 232, "T4, T3", c=RED, extra=B)
# lower strip
t(20, 292, "In the tissues: one iodine atom decides", extra=B)
box(270, 312, 110, 44, INK, ["T4", "4 iodine atoms"])
box(80, 312, 110, 44, INK, ["reverse T3", "3 I, inactive"])
box(480, 312, 180, 44, RED, ["T3", "3 I, binds the receptor"])
ar("M380 334 H476", "g")
ar("M270 334 H194", "a")
t(428, 326, "DIO2, DIO1", "middle", GREEN, 'font-size="11"')
t(232, 326, "DIO3", "middle", extra='font-size="11"')
t(428, 352, "outer ring", "middle", extra='font-size="11"')
t(232, 352, "inner ring", "middle", extra='font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
