"""The two kinds of 2 x 2 orthogonal matrix acting on an asymmetric shape.

Left: the rotation by 30 degrees, det = +1. Right: the reflection in the line at 30 degrees,
matrix [[cos 60, sin 60], [sin 60, -cos 60]], det = -1. In both panels the original shape is
dashed grey and its image solid; every corner stays at the same distance from the origin (the thin
circle passes through the outermost corner before and after), but only the reflection turns the shape
over, so the flag points the other way.
Used by content/algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/rotation-and-reflection.py
"""
from math import cos, sin, radians, hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 620, 330
S = 52                                       # pixels per unit
CENTRES = ((165, 200), (465, 200))           # pixel position of the origin in each panel
# A flag: pole from (0, 0) to (0, 2.4), cloth to the right at the top.
SHAPE = [(0, 0), (0.25, 0), (0.25, 1.5), (1.5, 1.95), (0.25, 2.4), (0, 2.4)]
T = radians(30)
ROT = ((cos(T), -sin(T)), (sin(T), cos(T)))
REF = ((cos(2 * T), sin(2 * T)), (sin(2 * T), -cos(2 * T)))


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def apply(m, p):
    return (m[0][0] * p[0] + m[0][1] * p[1], m[1][0] * p[0] + m[1][1] * p[1])


def poly(pts, c, **attr):
    cx, cy = c
    s = " ".join(f"{round(cx + S * x)},{round(cy - S * y)}" for x, y in pts)
    extra = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attr.items())
    return f'<polygon points="{s}" {extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
r = max(hypot(*p) for p in SHAPE)            # distance of the farthest corner
for (cx, cy), m, colour, title in ((CENTRES[0], ROT, BLUE, "rotation by 30°"),
                                    (CENTRES[1], REF, RED, "reflection in the line at 30°")):
    out.append(f'<path d="M{cx - 150} {cy}H{cx + 150}M{cx} {cy + 110}V{cy - 160}" stroke="#bdb7ae"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{round(S * r)}" fill="none" stroke="#8a8580" '
               f'stroke-width="1"/>')
    out.append(poly(SHAPE, (cx, cy), fill="none", stroke="#8a8580", stroke_width="1.5",
                    stroke_dasharray="5 3"))
    out.append(poly([apply(m, p) for p in SHAPE], (cx, cy), fill=colour, fill_opacity="0.25",
                    stroke=colour, stroke_width="2"))
    out.append(f'<text x="{cx}" y="22" text-anchor="middle">{title}</text>')
    out.append(f'<text x="{cx}" y="{H - 12}" text-anchor="middle">det = '
               f'{"+1" if det(m) > 0 else "−1"}</text>')
# rotation arrow: arc outside the circle, from 92 to 118 degrees
c = CENTRES[0]
a0, a1, rr = radians(92), radians(118), 2.75 * S
x0, y0 = c[0] + rr * cos(a0), c[1] - rr * sin(a0)
x1, y1 = c[0] + rr * cos(a1), c[1] - rr * sin(a1)
out.append(f'<path d="M{round(x0)} {round(y0)}A{round(rr)} {round(rr)} 0 0 0 {round(x1)} {round(y1)}" '
           f'fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<polygon points="{round(x1)},{round(y1)} {round(x1 + 9)},{round(y1 - 3)} '
           f'{round(x1 + 5)},{round(y1 + 6)}" fill="{INK}"/>')
# mirror line at 30 degrees through the origin
c = CENTRES[1]
L = 2.9
out.append(f'<line x1="{round(c[0] - S * L * cos(T))}" y1="{round(c[1] + S * L * sin(T))}" '
           f'x2="{round(c[0] + S * L * cos(T))}" y2="{round(c[1] - S * L * sin(T))}" stroke="{INK}" '
           f'stroke-width="1.5" stroke-dasharray="10 4 2 4"/>')
out.append(f'<text x="{round(c[0] + S * L * cos(T)) - 4}" y="{round(c[1] - S * L * sin(T)) - 8}" '
           f'text-anchor="end">mirror</text>')
# legend
out.append(f'<line x1="250" y1="{H - 40}" x2="284" y2="{H - 40}" stroke="#8a8580" stroke-width="1.5" '
           f'stroke-dasharray="5 3"/><text x="290" y="{H - 36}">original</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
