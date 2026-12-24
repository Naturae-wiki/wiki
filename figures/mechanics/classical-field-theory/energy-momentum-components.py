"""The sixteen components of the energy-momentum tensor, and the stress of an electric field.

(a) The matrix T^{mu nu} with the first index numbering rows (0: density, i: flux in direction i)
and the second numbering columns (0: energy, i: component i of momentum).
(b) Forces that the surrounding field exerts on a block of field between two charged plates:
the field pulls along its lines and pushes across them, both with size eps0 E^2 / 2.
Used by content/mechanics/classical-field-theory/energy-momentum-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/classical-field-theory/energy-momentum-components.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
X0, Y0, C = 92, 78, 56          # corner and cell size of the matrix
SUP = "⁰¹²³"


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def arrow(x0, y0, x1, y1, color):
    """Straight horizontal or vertical arrow."""
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
    head = f"M{x1 - 8 * dx - 5 * dy} {y1 - 8 * dy - 5 * dx}L{x1} {y1}L{x1 - 8 * dx + 5 * dy} {y1 - 8 * dy + 5 * dx}"
    return f'<path d="M{x0} {y0}L{x1} {y1}{head}" stroke="{color}" stroke-width="2.5" fill="none"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append('<text x="8" y="18">(a) components T<tspan font-size="11" dy="-4">μν</tspan></text>'.replace("T<", it("T") + "<"))
for m in range(4):
    for n in range(4):
        col = RED if m == n == 0 else BLUE if n == 0 else GREEN if m == 0 else OCHRE
        op = 0.38 if (m == n and m > 0) else 0.18
        x, y = X0 + n * C, Y0 + m * C
        out.append(f'<rect x="{x}" y="{y}" width="{C}" height="{C}" fill="{col}" fill-opacity="{op}" stroke="{INK}" stroke-width="0.7"/>')
        out.append(f'<text x="{x + 17}" y="{y + 24}" font-size="14">{it("T")}{SUP[m]}{SUP[n]}</text>')
        what = "u" if m == n == 0 else "S/c" if n == 0 else "cg" if m == 0 else "p" if m == n else "shear"
        dx = {"u": 24, "S/c": 18, "cg": 21, "p": 24, "shear": 11}[what]
        body = what if what == "shear" else it(what)
        out.append(f'<text x="{x + dx}" y="{y + 44}">{body}</text>')
out.append(f'<text x="{X0 + 4}" y="{Y0 - 24}">energy</text><text x="{X0 + C + 36}" y="{Y0 - 24}">momentum</text>')
for n, s in enumerate("txyz"):
    if n:
        out.append(f'<text x="{X0 + n * C + 24}" y="{Y0 - 8}">{it(s)}</text>')
        out.append(f'<text x="{X0 - 8}" y="{Y0 + n * C + 32}" text-anchor="end">flux, {it(s)}</text>')
out.append(f'<text x="{X0 - 8}" y="{Y0 + 32}" text-anchor="end">density</text>')
# (b) field between plates
PX0, PX1, PY0, PY1 = 372, 640, 50, 262
out.append(f'<text x="352" y="18">(b) stress of a uniform electric field</text>')
out.append(f'<rect x="{PX0 - 10}" y="{PY0}" width="10" height="{PY1 - PY0}" fill="{INK}"/>'
           f'<rect x="{PX1}" y="{PY0}" width="10" height="{PY1 - PY0}" fill="{INK}"/>')
lines = "".join(f"M{PX0} {y}H{PX1}M{PX0 + 34} {y - 4}l7 4l-7 4" for y in range(66, 260, 30))
out.append(f'<path d="{lines}" stroke="{BLUE}" stroke-width="1" fill="none"/>')
BX0, BX1, BY0, BY1 = 456, 556, 111, 201
out.append(f'<rect x="{BX0}" y="{BY0}" width="{BX1 - BX0}" height="{BY1 - BY0}" fill="#ffffff" fill-opacity="0.8" stroke="{INK}" stroke-dasharray="5 3"/>')
out.append(arrow(BX0, 141, BX0 - 36, 141, RED) + arrow(BX0, 171, BX0 - 36, 171, RED))
out.append(arrow(BX1, 141, BX1 + 36, 141, RED) + arrow(BX1, 171, BX1 + 36, 171, RED))
for x in (486, 526):
    out.append(arrow(x, BY0 - 36, x, BY0, GREEN) + arrow(x, BY1 + 36, x, BY1, GREEN))
out.append(f'<text x="470" y="152" fill="{RED}">pull along {it("E")}</text>')
out.append(f'<text x="466" y="174" fill="{GREEN}">push across {it("E")}</text>')
out.append(f'<text x="{PX0 - 9}" y="{PY0 - 7}">+</text><text x="{PX1 + 1}" y="{PY0 - 7}">−</text>')
out.append(f'<text x="{PX0 + 50}" y="{PY1 - 19}" fill="{BLUE}">{it("E")}</text>')
out.append(f'<text x="374" y="{PY1 + 24}">force per area {it("ε")}₀{it("E")}²/2 on every face</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
