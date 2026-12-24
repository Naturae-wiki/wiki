"""Crossed electric and magnetic fields seen from moving frames.

E along y and B along z with E = 0.5 cB; the frame moves at speed beta c along x.
Left: E'/(cB) = g (0.5 - beta) and B'/B = g (1 - 0.5 beta), g = 1/sqrt(1 - beta^2).
Right: the same states in the plane (E'/c, B'), all on the hyperbola B'^2 - E'^2/c^2 = 0.75 B^2.
Used by content/electromagnetism/relativistic-electrodynamics/electromagnetic-field-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/relativistic-electrodynamics/boost-of-crossed-fields.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 340


def fields(b):
    g = 1 / sqrt(1 - b * b)
    return g * (0.5 - b), g * (1 - 0.5 * b)


def left(b, f):
    return 185 + 150 * b, 210 - 85 * f


def right(e, m):
    return 535 + 85 * e, 280 - 115 * m


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def num(v):
    return f"{v:g}".replace("-", "−")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Left: axes at the left edge and at field zero
bs = [-0.7 + 0.02 * i for i in range(81)]
x0 = left(-0.8, 0)[0]
out.append(f'<path d="M{x0:.0f} 55V310M{x0:.0f} 210H330" stroke="{INK}" fill="none"/>')
for f in (-1, 0, 1):
    y = left(0, f)[1]
    out.append(f'<path d="M{x0 - 4:.0f} {y:.0f}h4" stroke="{INK}"/>' + text(x0 - 8, y + 5, num(f), "end"))
for b in (-0.5, 0, 0.5):
    x = left(b, 0)[0]
    out.append(f'<path d="M{x:.0f} 210v4" stroke="{INK}"/>' + text(x, 230, num(b)))
out.append(line([left(b, fields(b)[1]) for b in bs], BLUE))
out.append(line([left(b, fields(b)[0]) for b in bs], RED, "7 4"))
out.append(text(210, 108, "B′ / B", "start", BLUE))
out.append(text(82, 160, "E′ / cB", "start", RED))
out.append(text(322, 200, "β", "end"))
out.append(text(x0, 36, "fields seen from the moving frame", "start"))
# Right: hyperbola and the two asymptotes E' = +-cB'
out.append(f'<path d="M400 280H685M535 45V292" stroke="{INK}" fill="none"/>')
out.append(line([right(-1.7, 1.7), right(0, 0), right(1.7, 1.7)], INK, "2 3", 1.2))
es = [-1.55 + 0.1 * i for i in range(32)]
out.append(line([right(e, sqrt(0.75 + e * e)) for e in es], BLUE))
for b, dx, dy, a in ((-0.6, -12, 0, "end"), (0, 0, 21, "middle"), (0.5, 8, -42, "start"), (0.8, 0, 21, "middle")):
    x, y = right(*fields(b))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>')
    out.append(text(x + dx, y + dy, f"β = {num(b)}", a))
out.append('<path d="M556 143L538 175" stroke="%s" stroke-width="1"/>' % INK)
for e in (-1, 1):
    x = right(e, 0)[0]
    out.append(f'<path d="M{x:.0f} 280v4" stroke="{INK}"/>' + text(x, 299, num(e)))
y = right(0, 1)[1]
out.append(f'<path d="M531 {y:.0f}h4" stroke="{INK}"/>')
out.append(text(527, y + 5, 1, "end"))
out.append(text(540, 322, "E′ / cB"))
out.append(text(535, 36, "B′ / B"))
out.append(text(620, 238, "E′ = cB′", "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
