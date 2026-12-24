"""Microcausality for the free scalar field, in natural units.

Left: the light cone of an event y. At an event x outside the cone (spacelike separation) the
commutator of phi(x) and phi(y) vanishes; inside the cone it does not. Right: the vacuum
correlation D(r) of the field at two points a distance r apart at equal times,
D(r) = m K1(m r) / (4 pi^2 r), shown as the ratio r^2 D(r) 4 pi^2 = m r K1(m r) to its massless
value: it is not zero at spacelike separation, while the commutator D(r) - D(-r) is exactly zero.
K1 is computed from its integral representation.
Used by content/quantum-field-theory/canonical-quantization/causality-and-microcausality.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/microcausality-light-cone.py
"""
from math import cosh, exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
CX, CY, R = 165, 150, 115    # left panel: pixel position of the event y, half-size of the diagram
PX0, PX1 = 400, 635          # right panel: pixel columns of m r = 0 and m r = Z_MAX
PY0, PY1 = 240, 40           # right panel: pixel rows of ratio 0 and ratio 1
Z_MAX = 6.0


def bessel_k1(z, steps=4000, t_max=12.0):
    """Modified Bessel function K1(z) = integral of exp(-z cosh t) cosh t over t from 0 to infinity."""
    h = t_max / steps
    total = 0.5 * exp(-z)
    for i in range(1, steps + 1):
        c = cosh(i * h)
        if z * c > 700:
            break
        total += exp(-z * c) * c
    return total * h


def ratio(z):
    """m r K1(m r): the correlation D(r) divided by its massless value 1 / (4 pi^2 r^2)."""
    return z * bessel_k1(z) if z > 0 else 1.0


def zx(z):
    return round(PX0 + z / Z_MAX * (PX1 - PX0))


def ry(v):
    return round(PY0 - v * (PY0 - PY1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: light cone of y ---
# hatched spacelike wedges (left and right of the cone)
out.append(f'<path d="M{CX} {CY}L{CX + R} {CY - R}V{CY + R}ZM{CX} {CY}L{CX - R} {CY - R}V{CY + R}Z" '
           f'fill="{BLUE}" fill-opacity="0.12"/>')
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{CX - R} {CY}H{CX + R}M{CX} {CY + R}V{CY - R}" stroke-width="0.6"/>')
out.append(f'<path d="M{CX - R} {CY + R}L{CX + R} {CY - R}M{CX - R} {CY - R}L{CX + R} {CY + R}" '
           f'stroke-width="1.5" stroke-dasharray="6 3"/>')
# --- Right: axes ---
out.append(f'<path d="M{PX0} {PY1 - 12}V{PY0}H{PX1}"/>')
ticks = "".join(f"M{zx(z)} {PY0}v4" for z in range(0, 7))
ticks += "".join(f"M{PX0} {ry(v / 2)}h-4" for v in range(0, 3))
out.append(f'<path d="{ticks}"/>')
curve = " ".join(f"{zx(i / 10)},{ry(ratio(i / 10))}" for i in range(0, 61, 3))
out.append(f'<polyline points="{curve}" stroke-width="2"/>')
out.append(f'<path d="M{PX0} {ry(1)}H{PX1}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{PX0} {PY0}H{PX1}" stroke="{RED}" stroke-width="3" stroke-dasharray="9 5"/>')
out.append("</g>")
# events: y (circle), x timelike (square), x spacelike (triangle)
out.append(f'<circle cx="{CX}" cy="{CY}" r="5" fill="{INK}"/>')
TX, TY = CX + 28, CY - 78
SX, SY = CX + 82, CY - 30
out.append(f'<rect x="{TX - 5}" y="{TY - 5}" width="10" height="10" fill="{RED}"/>')
out.append(f'<polygon points="{SX},{SY - 6} {SX - 6},{SY + 5} {SX + 6},{SY + 5}" fill="{BLUE}"/>')
# marked point m r = 1 on the curve
out.append(f'<circle cx="{zx(1)}" cy="{ry(ratio(1.0))}" r="4" fill="{GREEN}"/>')

# --- Text (no italics inside centred text) ---
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX}" y="{CY - R - 8}">time</text>')
out.append(f'<text x="{CX}" y="{CY - R + 22}" font-size="11">future of y</text>')
out.append(f'<text x="{CX}" y="{CY + R - 14}" font-size="11">past of y</text>')
out.append(f'<text x="{CX}" y="{CY + R + 22}">dashed: light cone of the event y</text>')
out.append(f'<text x="{(PX0 + PX1) // 2}" y="{PY0 + 36}">separation m r at equal times</text>')
for z in range(0, 7):
    out.append(f'<text x="{zx(z)}" y="{PY0 + 17}">{z}</text>')
out.append("</g>")
out.append(f'<text x="{CX + R + 6}" y="{CY + 4}">space</text>')
out.append(f'<text x="{CX - 27}" y="{CY - 6}">{it("y")}</text>')
out.append(f'<text x="{TX + 9}" y="{TY + 4}" fill="{RED}" font-size="11">{it("x")}: ≠ 0</text>')
out.append(f'<text x="{SX - 22}" y="{SY + 20}" fill="{BLUE}" font-size="11">{it("x")}′: [φ, φ] = 0</text>')
out.append(f'<text x="{CX - R + 3}" y="{CY + 34}" fill="{BLUE}" font-size="11">spacelike</text>')
out.append('<g text-anchor="end">')
for v in range(0, 3):
    out.append(f'<text x="{PX0 - 7}" y="{ry(v / 2) + 4}">{v / 2:g}</text>')
out.append("</g>")
out.append(f'<text x="{PX0 + 6}" y="{PY1 - 12}" font-size="11">correlation {it("D")}({it("r")}) ÷ massless value</text>')
out.append(f'<text x="{zx(1) + 9}" y="{ry(ratio(1.0)) - 4}" fill="{GREEN}" font-size="11">'
           f'{ratio(1.0):.2f} at {it("r")} = 1/{it("m")}</text>')
out.append(f'<text x="{zx(2.2)}" y="{ry(0.86)}" font-size="11">solid: {it("m r")} K₁({it("m r")}), not zero</text>')
out.append(f'<text x="{zx(2.2)}" y="{ry(0.78)}" fill="{RED}" font-size="11">dashed: commutator = 0</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
