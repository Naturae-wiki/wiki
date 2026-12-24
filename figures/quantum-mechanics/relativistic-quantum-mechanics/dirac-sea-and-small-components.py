"""Dirac equation: the filled negative-energy states, and the size of the lower components.

Left: a photon of energy above 2mc^2 lifts an electron out of the filled sea and leaves a hole.
Right: for a plane wave of positive energy, the speed v/c = cp/E and the share of the two lower
components in psi^dagger psi, (E - mc^2)/2E, against cp/mc^2.
Used by content/quantum-mechanics/relativistic-quantum-mechanics/dirac-equation.md.
Run: python figures/quantum-mechanics/relativistic-quantum-mechanics/dirac-sea-and-small-components.py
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


W, H = 660, 300
out = []

# --- Left: the Dirac sea ---
ey = lambda e: 140 - 42 * e
X0, X1 = 74, 300
out.append(f'<rect x="{X0}" y="{ey(3):.0f}" width="{X1 - X0}" height="{ey(1) - ey(3):.0f}" fill="none" stroke="{BLUE}"/>')
out.append(f'<rect x="{X0}" y="{ey(-1):.0f}" width="{X1 - X0}" height="{ey(-3) - ey(-1):.0f}" fill="#e9dcd8" stroke="{RED}"/>')
for i in range(8):
    for j in range(3):
        x, y = X0 + 18 + 27 * i, ey(-1.32 - 0.63 * j)
        if (i, j) == (4, 0):
            out.append(f'<circle cx="{x}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="{RED}" stroke-width="1.8"/>')
            hx, hy = x, y
        else:
            out.append(f'<circle cx="{x}" cy="{y:.1f}" r="4.5" fill="{RED}"/>')
out.append(arrow(hx, hy - 8, hx, ey(1.5) + 8, INK, 1.6))
out.append(f'<circle cx="{hx}" cy="{ey(1.5):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(text(hx + 10, ey(1.5) + 4, "electron", "start", BLUE))
out.append(text(X0 + 8, ey(2.65), "empty states", "start", BLUE))
out.append(text(X0 + 8, ey(0) + 4, f'gap 2{it("mc")}²', "start"))
out.append(text(hx + 8, ey(0.12), "photon,", "start"))
out.append(text(hx + 8, ey(-0.23), f'energy &gt; 2{it("mc")}²', "start"))
out.append(text(X0 + 8, ey(-0.72), "hole = positron", "start", RED))
out.append(arrow(X0 + 104, ey(-0.72) + 1, hx - 7, hy - 3, RED, 1.2))
out.append(line([(58, ey(3)), (58, ey(-3))], width=1))
for e in (-3, -2, -1, 0, 1, 2, 3):
    out.append(line([(58, ey(e)), (54, ey(e))], width=1) + text(51, ey(e) + 4, num(e), "end"))
out.append(f'<text transform="translate(18 140) rotate(-90)" text-anchor="middle" font-size="12">energy E / mc²</text>')
out.append(text(187, ey(-3) + 20, "filled negative-energy states (the sea)", color=RED))

# --- Right: speed and share of the lower components ---
px = lambda p: 382 + 65 * p
qy = lambda v: 254 - 222 * v
en = lambda p: sqrt(p * p + 1)
grid = [i / 15 for i in range(61)]
out.append(line([(px(0), qy(1.05)), (px(0), qy(0)), (px(4), qy(0))], width=1))
for v in (0.5, 1):
    out.append(line([(px(0), qy(v)), (px(4), qy(v))], width=0.8, dash="2 3"))
out.append(line([(px(p), qy(p / en(p))) for p in grid], BLUE, 2.2))
out.append(line([(px(p), qy((en(p) - 1) / 2 / en(p))) for p in grid], RED, 2.2, "7 4"))
for p in range(5):
    out.append(line([(px(p), qy(0)), (px(p), qy(0) + 4)], width=1) + text(px(p), qy(0) + 17, p))
for v in (0, 0.5, 1):
    out.append(line([(px(0), qy(v)), (px(0) - 4, qy(v))], width=1) + text(px(0) - 7, qy(v) + 4, num(v), "end"))
out.append(text(px(2), qy(0) + 36, f'momentum {it("cp")} / {it("mc")}²'))
pe = 1 / 0.51099895
out.append(f'<circle cx="{px(pe):.1f}" cy="{qy(pe / en(pe)):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(f'<rect x="{px(pe) - 4.5:.1f}" y="{qy((en(pe) - 1) / 2 / en(pe)) - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
out.append(text(px(2.05), qy(0.79), f'speed {it("v")}/{it("c")}', "start", BLUE))
out.append(text(px(1.3), qy(0.07), "share of the lower components", "start", RED, 11))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n'
       + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
