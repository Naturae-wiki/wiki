"""Klein paradox: allowed energies on both sides of a step, and the transmission probability.

Left: on each side energies above V + mc^2 and below V - mc^2 are allowed; an electron of energy
E = 2mc^2 meets a step of height V0 = 5mc^2 and enters the lower band on the right.
Right: T = 4 kappa/(1 + kappa)^2 against V0 for E = 2mc^2, from matching the Dirac spinor at x = 0.
Used by content/quantum-mechanics/relativistic-quantum-mechanics/klein-paradox.md.
Run: python figures/quantum-mechanics/relativistic-quantum-mechanics/klein-step-bands-and-transmission.py
"""
import re
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, size=12):
    """Text at (x, y)."""
    s = str(s)
    if "<tspan" in s and anchor != "start":
        # Some renderers misplace centred text made of several spans: start it at an estimated x.
        plain = re.sub("<[^>]*>", "", s)
        x -= 0.58 * size * len(plain) * (0.5 if anchor == "middle" else 1)
        anchor = "start"
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>'


def line(points, color=INK, width=2, dash=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=1.5):
    """Straight arrow with a small open head at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    a = (x2 - 7 * ux - 3.5 * uy, y2 - 7 * uy + 3.5 * ux)
    b = (x2 - 7 * ux + 3.5 * uy, y2 - 7 * uy - 3.5 * ux)
    return line([(x1, y1), (x2, y2)], color, width) + line([a, (x2, y2), b], color, width)


def num(v):
    return f"{v:g}".replace("-", "−")


W, H = 660, 310
out = []


def transmission(e, v0):
    """Transmission probability of the Dirac step; energies in units of mc^2."""
    u = e - v0
    if abs(u) <= 1:
        return 0.0
    a = sqrt(e * e - 1) / (e + 1)
    b = sqrt(u * u - 1) / abs(u + 1)
    k = b / a
    return 4 * k / (1 + k) ** 2


# --- Left: allowed energies ---
ey = lambda e: 208 - 25 * e
X0, XM, X1 = 62, 186, 310
HI, LO = 7.4, -2.6
for xa, xb, v in ((X0, XM, 0), (XM, X1, 5)):
    out.append(f'<rect x="{xa}" y="{ey(HI):.1f}" width="{xb - xa}" height="{ey(v + 1) - ey(HI):.1f}" fill="#dfe7ec"/>')
    out.append(f'<rect x="{xa}" y="{ey(v - 1):.1f}" width="{xb - xa}" height="{ey(LO) - ey(v - 1):.1f}" fill="#eedfdb"/>')
    out.append(line([(xa, ey(v + 1)), (xb, ey(v + 1))], BLUE, 1.6))
    out.append(line([(xa, ey(v - 1)), (xb, ey(v - 1))], RED, 1.6, "6 3"))
    out.append(line([(xa, ey(v)), (xb, ey(v))], INK, 1.8))
out.append(line([(XM, ey(0)), (XM, ey(5))], INK, 1.8))
out.append(arrow(X0 + 6, ey(2), XM - 4, ey(2), INK, 2) + arrow(XM + 4, ey(2), X1 - 6, ey(2), INK, 2))
out.append(text(X0 + 8, ey(2) - 6, f'{it("E")} = 2{it("mc")}²', "start"))
out.append(text(XM + 62, ey(2) - 6, "transmitted"))
out.append(text(124, ey(5), "positive energies", color=BLUE, size=11))
out.append(text(124, ey(-2.1), "negative energies", color=RED, size=11))
out.append(text(248, ey(6.6), "positive energies", color=BLUE, size=11))
out.append(text(248, ey(0), "negative energies", color=RED, size=11))
out.append(text(XM + 62, ey(5) + 15, 'V = V<tspan font-size="9" dy="3">0</tspan><tspan dy="-3"> = 5mc²</tspan>'))
out.append(text(124, ey(0) + 14, f'{it("V")} = 0'))
out.append(line([(X0, ey(HI)), (X0, ey(LO)), (X1, ey(LO))], width=1))
for e in range(-2, 8):
    out.append(line([(X0, ey(e)), (X0 - 4, ey(e))], width=1) + text(X0 - 7, ey(e) + 4, num(e), "end"))
out.append(f'<text transform="translate(18 146) rotate(-90)" text-anchor="middle" font-size="12">energy / mc²</text>')
out.append(text(XM, ey(LO) + 19, f'{it("x")} = 0'))

# --- Right: transmission against the height of the step ---
vx = lambda v: 384 + 32 * v
ty = lambda t: 258 - 222 * t
out.append(f'<rect x="{vx(1)}" y="{ty(1)}" width="64" height="222" fill="#ece8e1"/>')
out.append(line([(vx(0), ty(1.04)), (vx(0), ty(0)), (vx(8), ty(0))], width=1))
limit = 2 * sqrt(3) / (2 + sqrt(3))
out.append(line([(vx(3), ty(limit)), (vx(8), ty(limit))], GREEN, 1.4, "6 4"))
low = [i / 20 for i in range(19)] + [0.93, 0.96, 0.98, 0.99, 0.997, 1]
high = [3, 3.002, 3.01, 3.03, 3.06, 3.1, 3.15, 3.2, 3.3, 3.4, 3.5] + [3.5 + i / 8 for i in range(1, 37)]
out.append(line([(vx(v), ty(transmission(2, v))) for v in low], BLUE, 2.2))
out.append(line([(vx(1), ty(0)), (vx(3), ty(0))], BLUE, 3))
out.append(line([(vx(v), ty(transmission(2, v))) for v in high], RED, 2.2))
out.append(f'<circle cx="{vx(5)}" cy="{ty(transmission(2, 5)):.1f}" r="5" fill="{RED}"/>')
out.append(text(vx(5) + 6, ty(transmission(2, 5)) + 19, f'{it("T")} = {transmission(2, 5):.3f}', "start", RED))
out.append(text(vx(8), ty(limit) - 6, f'limit {limit:.3f}', "end", GREEN))
out.append(text(vx(2), ty(0.55), "total") + text(vx(2), ty(0.55) + 15, "reflection"))
out.append(text(vx(4.1), ty(0.35), "Klein region", "start", RED))
for v in range(9):
    out.append(line([(vx(v), ty(0)), (vx(v), ty(0) + 4)], width=1) + text(vx(v), ty(0) + 17, v))
for t in (0, 0.5, 1):
    out.append(line([(vx(0), ty(t)), (vx(0) - 4, ty(t))], width=1) + text(vx(0) - 7, ty(t) + 4, num(t), "end"))
out.append(text(vx(4), ty(0) + 36, f'step height {it("V")}<tspan font-size="9" dy="3">0</tspan><tspan dy="-3"> / {it("mc")}²</tspan>'))
out.append(f'<text transform="translate(345 147) rotate(-90)" text-anchor="middle" font-size="12">transmission probability T</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n'
       + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
