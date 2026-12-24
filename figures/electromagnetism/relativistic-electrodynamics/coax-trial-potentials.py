"""The static action principle for the field in a coaxial cable (outer radius five times the inner).

Left: trial potentials (s^p - b^p)/(a^p - b^p) between the conductors for p = 1 and p = -1.5 and the
limit p -> 0, the logarithm that solves Laplace's equation. Right: field energy of the trial
potential, p coth(p ln(b/a)/2) in units of its value at p = 0; the minimum is the true field.
Used by content/electromagnetism/relativistic-electrodynamics/electromagnetic-lagrangian.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/relativistic-electrodynamics/coax-trial-potentials.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


K = 5.0                                 # b/a


def phi(s, p):
    """Trial potential at s = r/a: 1 on the inner conductor, 0 on the outer."""
    return 1 - log(s) / log(K) if p == 0 else (s ** p - K ** p) / (1 - K ** p)


def energy(p):
    """Energy of the trial field divided by that of the true one."""
    x = p * log(K) / 2
    return 1.0 if abs(x) < 1e-9 else x / tanh(x)


X0, X1, Y0, Y1 = 58, 300, 262, 28
U0, U1 = 405, 640
E0, E1 = 0.9, 1.8


def lx(s):
    return X0 + (s - 1) / (K - 1) * (X1 - X0)


def ly(v):
    return Y0 - v * (Y0 - Y1)


def rx(p):
    return U0 + (p + 2) / 4 * (U1 - U0)


def ry(e):
    return Y0 - (e - E0) / (E1 - E0) * (Y0 - Y1)


line([(X0, Y1 - 8), (X0, Y0), (X1 + 5, Y0)], INK, 1)
line([(U0, Y1 - 8), (U0, Y0), (U1 + 5, Y0)], INK, 1)
for s in range(1, 6):
    line([(lx(s), Y0), (lx(s), Y0 + 5)], INK, 1)
    text(lx(s), Y0 + 20, str(s))
for v in (0, 0.5, 1):
    line([(X0 - 5, ly(v)), (X0, ly(v))], INK, 1)
    text(X0 - 9, ly(v) + 5, f"{v:g}", "end")
TRIALS = ((1, BLUE, "8 4", 2), (-1.5, GREEN, "2 3", 2), (0, RED, "", 2.8))
for p, color, dash, width in TRIALS:
    line([(lx(1 + 4 * i / 50), ly(phi(1 + 4 * i / 50, p))) for i in range(51)], color, width, dash)
text(lx(3.1), ly(phi(3.1, 1)) - 9, "p = 1", "start", BLUE)
text(lx(2.0), ly(0.36), "p = 0", "start", RED)
text(lx(1.12), ly(0.1), "p = −1.5", "start", GREEN)
text((X0 + X1) / 2, Y0 + 40, "distance from the axis, r / a")
for q in range(-2, 3):
    line([(rx(q), Y0), (rx(q), Y0 + 5)], INK, 1)
    text(rx(q), Y0 + 20, str(q).replace("-", "−"))
for e in (1, 1.2, 1.4, 1.6, 1.8):
    line([(U0 - 5, ry(e)), (U0, ry(e))], INK, 1)
    text(U0 - 9, ry(e) + 5, f"{e:.1f}", "end")
line([(U0, ry(1)), (U1, ry(1))], INK, 0.8, "2 3")
line([(rx(-2 + i / 15), ry(energy(-2 + i / 15))) for i in range(61)], INK, 2.2)
for p, color, *_ in TRIALS:
    circle(rx(p), ry(energy(p)), 5, color, 1.5, color)
text(rx(0), ry(1.14) , "true field", color=RED)
text((U0 + U1) / 2, Y0 + 40, "trial exponent p")
for x, s in ((16, "potential / V"), (356, "energy / true energy")):
    out.append(f'<text transform="translate({x} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" '
               f'font-size="13" fill="{INK}">{s}</text>')

if __name__ == "__main__":
    for p, *_ in TRIALS:
        print(p, energy(p))
    save(660, 312)
