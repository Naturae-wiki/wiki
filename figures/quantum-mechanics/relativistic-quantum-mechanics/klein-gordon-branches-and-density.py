"""Klein-Gordon equation: the two energy branches, and a density that becomes negative.

Left: E = +-sqrt((cp)^2 + (mc^2)^2) in units of mc^2, with the gap of width 2 mc^2.
Right: psi = a e^{-iE1 t/hbar} + b e^{i(px - E2 t)/hbar} at t = 0 with p = 3mc and a = 2b (both
energies positive). The Klein-Gordon density rho goes below zero, |psi|^2 does not.
Used by content/quantum-mechanics/relativistic-quantum-mechanics/klein-gordon-equation.md.
Run: python figures/quantum-mechanics/relativistic-quantum-mechanics/klein-gordon-branches-and-density.py
"""
import re
from math import cos, hypot, pi, sqrt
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

# --- Left: energy branches ---
px = lambda p: 175 + 40 * p
ey = lambda e: 148 - 34 * e
out.append(f'<rect x="{px(-3)}" y="{ey(1)}" width="240" height="{ey(-1) - ey(1)}" fill="#ece8e1"/>')
out.append(line([(px(-3), ey(3.5)), (px(-3), ey(-3.5)), (px(3), ey(-3.5))], width=1))
out.append(line([(px(-3), ey(0)), (px(3), ey(0))], width=0.8, dash="2 3"))
grid = [i / 10 - 3 for i in range(61)]
out.append(line([(px(p), ey(sqrt(p * p + 1))) for p in grid], BLUE, 2.2))
out.append(line([(px(p), ey(-sqrt(p * p + 1))) for p in grid], RED, 2.2, "7 4"))
for p in range(-3, 4):
    out.append(line([(px(p), ey(-3.5)), (px(p), ey(-3.5) + 4)], width=1))
    out.append(text(px(p), ey(-3.5) + 17, num(p)))
for e in range(-3, 4):
    out.append(line([(px(-3), ey(e)), (px(-3) - 4, ey(e))], width=1))
    out.append(text(px(-3) - 7, ey(e) + 4, num(e), "end"))
out.append(text(px(0), ey(-3.5) + 36, f'momentum {it("cp")} / {it("mc")}²'))
out.append(f'<text transform="translate(16 148) rotate(-90)" text-anchor="middle" font-size="12">energy E / mc²</text>')
out.append(arrow(px(0), ey(0), px(0), ey(1)) + arrow(px(0), ey(0), px(0), ey(-1)))
out.append(text(px(0) + 7, ey(0) - 6, f'gap 2{it("mc")}²', "start"))
out.append(text(px(0), ey(2.45), "positive energy", color=BLUE))
out.append(text(px(0), ey(-2.6), "negative energy", color=RED))

# --- Right: density of a sum of two positive-energy waves, divided by its mean value ---
E1, E2, a, b = 1.0, sqrt(10), 2.0, 1.0
mean = E1 * a * a + E2 * b * b
rho = lambda s: 1 + (E1 + E2) * a * b * cos(2 * pi * s) / mean
mod = lambda s: 1 + 2 * a * b * cos(2 * pi * s) / (a * a + b * b)
sx = lambda s: 380 + 130 * s
ry = lambda r: 235 - 88 * r
grid = [i / 50 for i in range(101)]
for k in (0, 1):
    neg = [s for s in grid if rho(s) <= 0 and k <= s <= k + 1]
    lo, hi = min(neg), max(neg)
    pts = [(sx(lo - 0.005), ry(0))] + [(sx(s), ry(rho(s))) for s in neg] + [(sx(hi + 0.005), ry(0))]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{RED}" fill-opacity=".45"/>')
out.append(line([(sx(0), ry(2.35)), (sx(0), ry(-0.36))], width=1) + line([(sx(0), ry(0)), (sx(2), ry(0))], width=1))
out.append(line([(sx(s), ry(mod(s))) for s in grid], GREEN, 2, "6 4"))
out.append(line([(sx(s), ry(rho(s))) for s in grid], BLUE, 2.2))
for r in (0, 1, 2):
    out.append(line([(sx(0), ry(r)), (sx(0) - 4, ry(r))], width=1))
    out.append(text(sx(0) - 7, ry(r) + 4, r, "end"))
for s in (0.5, 1, 1.5, 2):
    out.append(line([(sx(s), ry(-0.36)), (sx(s), ry(-0.36) - 4)], width=1))
    out.append(text(sx(s), ry(-0.36) + 17, num(s)))
out.append(line([(sx(0), ry(-0.36)), (sx(2), ry(-0.36))], width=1))
out.append(text(sx(1), ry(-0.36) + 36, f'position {it("px")} / 2π{it("ħ")}'))
out.append(f'<text transform="translate(352 140) rotate(-90)" text-anchor="middle" font-size="12">density / mean value</text>')
out.append(line([(sx(0.2), 16), (sx(0.2) + 26, 16)], BLUE, 2.2) + text(sx(0.2) + 32, 20, f'{it("ρ")} (Klein–Gordon)', "start"))
out.append(line([(sx(1.42), 16), (sx(1.42) + 26, 16)], GREEN, 2, "6 4") + text(sx(1.42) + 32, 20, f'|{it("ψ")}|²', "start"))
out.append(text(sx(1), ry(0) + 17, "ρ &lt; 0", color=RED))
out.append(arrow(sx(0.84), ry(0) + 13, sx(0.58), ry(-0.1), RED, 1.2) + arrow(sx(1.16), ry(0) + 13, sx(1.42), ry(-0.1), RED, 1.2))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n'
       + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
