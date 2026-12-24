"""Sunlight through the atmosphere: two path lengths, and what survives of each colour.

Left: sketch of the Earth's surface with a layer of air (thickness exaggerated) and the paths of light
from an overhead and from a low Sun. Right: transmitted fraction exp(-m * column * sigma) with
sigma = 32 pi^3 (n-1)^2 / (3 N^2 lambda^4), for m = 1 and m = 38 air columns, clean isotropic air.
Used by content/electromagnetism/radiation/rayleigh-scattering.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/rayleigh-atmosphere-paths.py
"""
from math import atan2, cos, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 320
N, COLUMN, INDEX1 = 2.547e25, 2.147e29, 2.79e-4   # molecules per m^3 at sea level, per m^2, n - 1
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def arrow(x1, y1, x2, y2, color, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    line(f"M{x1:.1f} {y1:.1f}L{x2 - 8 * cos(a):.1f} {y2 - 8 * sin(a):.1f}", color, 2.4, extra)
    p = [(x2, y2)] + [(x2 - 10 * cos(a + k), y2 - 10 * sin(a + k)) for k in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


# --- Left: circles of radius R (ground) and R + D (top of the air), observer on top at (OX, OY) ---
OX, OY, R, D = 215, 235, 420, 45


def dy(x, r):
    """Pixel row of the circle of radius r at column x."""
    return OY + R - sqrt(r * r - (x - OX) ** 2)


xs = range(20, 341, 20)
top = "L".join(f"{x} {dy(x, R + D):.1f}" for x in xs)
gnd = "L".join(f"{x} {dy(x, R):.1f}" for x in xs)
back = "L".join(f"{x} {dy(x, R):.1f}" for x in reversed(xs))
out.append(f'<path d="M{top}L{back}z" fill="{BLUE}" fill-opacity=".16"/>')
line("M" + top, BLUE, 1.4, 'stroke-dasharray="5 4"')
line("M" + gnd, INK, 2.4)
arrow(OX, 80, OX, OY - 5, INK)
arrow(20, OY - 6, OX - 8, OY - 6, RED, 'stroke-dasharray="8 4"')
out.append(f'<circle cx="{OX}" cy="{OY - 4}" r="4" fill="{INK}"/>')
text(OX, 68, "Sun overhead")
text(20, OY - 54, "low Sun:", "start", RED)
text(20, OY - 37, "long path", "start", RED)
text(OX + 50, OY - 14, "air", color=BLUE)
text(OX, OY + 30, "ground")
text(180, 20, "two paths through the air")

# --- Right: transmitted fraction ---
X0, X1, Y0, Y1, L0, L1 = 420, 675, 262, 50, 400, 700


def px(l):
    return X0 + (l - L0) / (L1 - L0) * (X1 - X0)


def py(v):
    return Y0 - v * (Y0 - Y1)


def through(l, m):
    sigma = 32 * pi**3 * INDEX1**2 / (3 * N**2 * (l * 1e-9) ** 4)
    return exp(-m * COLUMN * sigma)


line(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(l):.1f} {Y0}v5" for l in range(400, 701, 100))
     + "".join(f"M{X0} {py(v / 4):.1f}h-5" for v in range(5)), w=1.4)
for l in range(400, 701, 100):
    text(px(l), Y0 + 20, str(l))
for v in (0, .5, 1):
    text(X0 - 9, py(v) + 5, f"{v:g}", "end")
for m, col, extra in ((1, INK, ""), (38, RED, 'stroke-dasharray="8 4"')):
    line("M" + "L".join(f"{px(l):.1f} {py(through(l, m)):.1f}" for l in range(400, 701, 10)), col, 2.6, extra)
text(px(560), py(.80), "Sun overhead")
text(px(570), py(.22), "Sun on the horizon", color=RED)
text((X0 + X1) / 2, Y0 + 42, "wavelength (nm)")
text((X0 + X1) / 2, 20, "share of the light not scattered")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
