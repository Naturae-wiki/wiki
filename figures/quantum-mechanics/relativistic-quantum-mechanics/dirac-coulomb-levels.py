"""Dirac levels of a one-electron atom with a fixed point nucleus of charge Ze.

Left: E/mc^2 against Z for 1s1/2, for the degenerate pair 2s1/2, 2p1/2 and for 2p3/2, with the
Schrodinger 1s value for comparison. Right: levels n = 1, 2, 3 sorted by the quantum number kappa;
the shifts from the dashed Bohr level are proportional to 1/(j+1/2) - 3/4n, enlarged separately
for each n.
Used by content/quantum-mechanics/relativistic-quantum-mechanics/fine-structure-from-dirac-theory.md.
Run: python figures/quantum-mechanics/relativistic-quantum-mechanics/dirac-coulomb-levels.py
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


W, H = 660, 320
ALPHA = 1 / 137.036
out = []


def dirac(n, k, z):
    """E/mc^2 for principal quantum number n and k = j + 1/2."""
    g = sqrt(max(k * k - (z * ALPHA) ** 2, 0))
    return (n - k + g) / hypot(n - k + g, z * ALPHA)


# --- Left: energy against Z ---
zx = lambda z: 56 + 1.72 * z
ey = lambda e: 262 - 232 * e
out.append(line([(zx(0), ey(1.03)), (zx(0), ey(0)), (zx(142), ey(0))], width=1))
for z in (0, 40, 80, 120):
    out.append(line([(zx(z), ey(0)), (zx(z), ey(0) + 4)], width=1) + text(zx(z), ey(0) + 17, z))
for e in (0, 0.5, 1):
    out.append(line([(zx(0), ey(e)), (zx(0) - 4, ey(e))], width=1) + text(zx(0) - 7, ey(e) + 4, num(e), "end"))
out.append(line([(zx(137.036), ey(1.03)), (zx(137.036), ey(0))], width=0.8, dash="2 3"))
grid = [2.5 * i for i in range(53)] + [132, 134, 135, 136, 136.6, 136.9, 137.036]
curve = lambda f: [(zx(z), ey(f(z))) for z in grid]
out.append(line(curve(lambda z: 1 - (z * ALPHA) ** 2 / 2), INK, 1.4, "2 3"))
out.append(line(curve(lambda z: dirac(1, 1, z)), RED, 2.2))
out.append(line(curve(lambda z: dirac(2, 1, z)), BLUE, 2.2, "7 4"))
out.append(line(curve(lambda z: dirac(2, 2, z)), GREEN, 2.2, "10 3 2 3"))
sub = lambda s: f'<tspan font-size="9" dy="3">{s}</tspan>'
out.append(text(zx(8), ey(0.24), f'solid: 1s{sub("1/2")}', "start", RED))
out.append(text(zx(8), ey(0.40), "dotted: 1s, Schrödinger", "start"))
out.append(text(zx(8), ey(0.32), f'dashed: 2s{sub("1/2")}<tspan dy="-3"> = 2p</tspan>{sub("1/2")}', "start", BLUE))
out.append(text(zx(8), ey(0.48), f'dash-dotted: 2p{sub("3/2")}', "start", GREEN))
out.append(text(zx(133), ey(0.04), "Z = 1/α", "end"))
out.append(text(zx(70), ey(0) + 36, f'nuclear charge number {it("Z")}'))
out.append(f'<text transform="translate(18 146) rotate(-90)" text-anchor="middle" font-size="12">energy E / mc²</text>')

# --- Right: levels sorted by kappa (shifts enlarged separately for each n) ---
COLS = [(-1, 1, "s", "1/2", RED), (1, 1, "p", "1/2", BLUE), (-2, 2, "p", "3/2", BLUE),
        (2, 2, "d", "3/2", GREEN), (-3, 3, "d", "5/2", GREEN)]
cx = lambda i: 398 + 55 * i
TOP = {3: 40, 2: 125, 1: 213}
for n, y0 in TOP.items():
    last = cx({1: 0, 2: 2, 3: 4}[n]) + 24
    out.append(line([(cx(0) - 24, y0), (last, y0)], width=1, dash="4 3"))
    out.append(text(cx(0) - 30, y0 + 4, f'{it("n")} = {n}', "end"))
    ys = []
    for i, (kappa, k, letter, j, color) in enumerate(COLS):
        if k > n or (kappa > 0 and k == n):
            continue
        y = y0 + 62 * (1 / k - 0.75 / n)
        out.append(line([(cx(i) - 17, y), (cx(i) + 17, y)], color, 3))
        out.append(text(cx(i), y + 15, f'{n}{letter}{sub(j)}', color=color))
        ys.append((i, y))
    for (i, y), (i2, y2) in zip(ys, ys[1:]):
        if abs(y - y2) < 0.1:
            out.append(line([(cx(i) + 19, y), (cx(i2) - 19, y2)], INK, 1, "2 2"))
for i, (kappa, *_rest) in enumerate(COLS):
    out.append(text(cx(i), 280, num(kappa)))
out.append(line([(cx(0) - 24, 263), (cx(4) + 24, 263)], width=1))
out.append(text(cx(2), 299, f'quantum number {it("κ")}'))
out.append(text(cx(4) + 24, 16, "dashed: Bohr level", "end"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n'
       + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
