"""Oscillation of three neutral mesons produced as K0, B0 and B_s0.

Probability per meson to be found at time t undecayed with the original flavor (solid) or with
the opposite one (dashed), and their sum (dotted), from the two-state formula with |q/p| = 1:
[exp(-G_1 t) + exp(-G_2 t) +- 2 exp(-(G_1 + G_2) t / 2) cos(dm t)] / 4.
Lifetimes: PDG tables in the Python package `particle`. Mass differences: 3.483e-12 MeV (K),
0.5065 ps^-1 (B0) and 17.7656 ps^-1 (B_s). The width difference of the B mesons is neglected.
Used by content/particle-physics/weak-interactions/k-and-b-mesons.md.
Run: python figures/particle-physics/weak-interactions/neutral-meson-oscillations.py
"""

from math import cos, exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="middle", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


HBAR = 6.582119569e-22                         # MeV s
TS, TL = 0.0895429, 51.1431                    # ns
# name, unit, G_1, G_2, dm, largest time, tick step, samples
SYSTEMS = [("K⁰", "ns", 1 / TS, 1 / TL, 3.483e-12 / HBAR * 1e-9, 1.2, 0.4, 60),
           ("B⁰", "ps", 1 / 1.5114, 1 / 1.5114, 0.5065, 9, 3, 50),
           ("B<tspan font-size='9' dy='3'>s</tspan><tspan dy='-3'>⁰</tspan>", "ps", 1 / 1.5149, 1 / 1.5149, 17.7656, 1.5, 0.5, 130)]


def prob(t, g1, g2, dm, sign):
    return (exp(-g1 * t) + exp(-g2 * t) + 2 * sign * exp(-(g1 + g2) * t / 2) * cos(dm * t)) / 4


out, Y0, Y1 = [], 45, 235
py = lambda p: Y1 - p * (Y1 - Y0)
for k, (name, unit, g1, g2, dm, tmax, step, n) in enumerate(SYSTEMS):
    x0, x1 = 55 + 208 * k, 230 + 208 * k
    px = lambda t: x0 + t / tmax * (x1 - x0)
    out.append(line([(x0, Y0), (x0, Y1), (x1, Y1)], width=1))
    for i in range(4):
        out += [line([(px(i * step), Y1), (px(i * step), Y1 + 4)], width=1), text(px(i * step), Y1 + 17, f"{i * step:g}")]
    for p in (0, 0.5, 1):
        out += [line([(x0 - 4, py(p)), (x0, py(p))], width=1), text(x0 - 7, py(p) + 4, f"{p:g}", "end")]
    out.append(text((x0 + x1) / 2, Y1 + 35, f"time ({unit})"))
    ts = [tmax * i / n for i in range(n + 1)]
    for f, color, dash, w in ((lambda t: prob(t, g1, g2, dm, 1) + prob(t, g1, g2, dm, -1), INK, "1 3", 1.2),
                              (lambda t: prob(t, g1, g2, dm, 1), BLUE, "", 2), (lambda t: prob(t, g1, g2, dm, -1), RED, "6 3", 2)):
        out.append(line([(px(t), py(f(t))) for t in (ts if w == 2 else ts[::3])], color, dash, w))
    out.append(text(x1 - 20, Y0 + 12, name, size=15))
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">probability</text>')
for x, s, color, dash in ((110, "original flavor", BLUE, ""), (285, "opposite flavor", RED, "6 3"), (465, "not yet decayed", INK, "1 3")):
    out += [line([(x, 18), (x + 30, 18)], color, dash), text(x + 37, 22, s, "start", color)]
save(out, 660, 280)
