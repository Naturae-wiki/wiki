"""Subbands and density of states of a 10 nm GaAs quantum well between Al0.3Ga0.7As barriers.

Left: energy of each subband against the wave number in the plane, E = E_n + hbar^2 k^2 / 2m.
Right, on the same energy axis: number of states per area and energy. It rises by m/(pi hbar^2)
at each level E_n. Dotted: 10 nm of bulk GaAs. The levels come from the matching conditions for a
finite well (masses 0.067 and 0.092 m_e, barrier 0.261 eV).
Used by content/condensed-matter-physics/semiconductors/quantum-wells.md.

Run: python figures/condensed-matter-physics/semiconductors/subbands-and-density-of-states.py
"""
import re
from math import cos, pi, sin, sqrt
from pathlib import Path

W, H = 660, 330
Y0, Y1 = 278, 22
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript: smaller and lower, then back to the line."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">&#8203;</tspan>'


def label_width(s):
    """Rough width in pixels of a 12 px label that contains tspans."""
    small = sum(len(t) for t in re.findall(r'font-size="9">([^<]*)<', s))
    plain = re.sub(r"<[^>]*>|&#8203;", "", s)
    return 0.6 * 12 * (len(plain) - 0.45 * sum(c in " ,.()/|ijlt:" for c in plain) - 0.25 * small)


def text(x, y, s, color=INK, anchor="start", extra=""):
    if "<" in s and anchor != "start":      # some viewers misplace anchored text with tspans
        x -= label_width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", fill="none", opacity=1):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    style += f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def curve(points, color=INK, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def rotated(x, y, s):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90)">{text(0, 0, s, anchor="middle")}</g>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

HB = 0.0380998          # hbar^2 / 2 m_e in eV nm^2
L, M_B, M_A, V = 10.0, 0.067, 0.092, 0.261


def mismatch(e, parity):
    kk, q = sqrt(M_B * e / HB), sqrt(M_A * (V - e) / HB)
    c, s = cos(kk * L / 2), sin(kk * L / 2)
    return kk / M_B * s - q / M_A * c if parity == 0 else kk / M_B * c + q / M_A * s


def bound_levels():
    found = []
    for parity in (0, 1):
        grid = [V * i / 4000 for i in range(1, 4000)]
        for a, b in zip(grid, grid[1:]):
            if mismatch(a, parity) * mismatch(b, parity) < 0:
                for _ in range(50):
                    c = (a + b) / 2
                    a, b = (a, c) if mismatch(a, parity) * mismatch(c, parity) <= 0 else (c, b)
                found.append(a)
    return sorted(found)


LEVELS = bound_levels()
STYLE = [(RED, ""), (BLUE, "8 4"), (GREEN, "2 3")]


def y(e):
    return Y0 - e / 0.29 * (Y0 - Y1)


def xk(k):
    return 180 + k / 0.72 * 125


def xg(g):
    return 380 + g / 3.3 * 240


# Unbound states above the barrier.
for a, b in ((55, 305), (380, 620)):
    out.append(f'<rect x="{a}" y="{Y1}" width="{b - a}" height="{y(V) - Y1:.1f}" fill="{INK}" opacity="0.1"/>')
    out.append(path(f"M{a} {Y1}V{Y0}H{b}"))
    out.append(path("".join(f"M{a} {y(e / 100):.1f}h-4" for e in (0, 5, 10, 15, 20, 25))))
    for e in (0, 5, 10, 15, 20, 25):
        out.append(text(a - 7, y(e / 100) + 4, str(e * 10), anchor="end"))
out.append(text(180, 15, "energies above 261 meV: not bound", anchor="middle"))

# Left: parabolas.
for e_n, (color, dash) in zip(LEVELS, STYLE):
    k_max = min(0.7, sqrt((V - e_n) * M_B / HB))
    pts = [(xk(k_max * i / 20), y(e_n + HB * (k_max * i / 20) ** 2 / M_B)) for i in range(-20, 21)]
    out.append(curve(pts, color, 2, dash))
out.append(path("".join(f"M{xk(k):.1f} {Y0}v4" for k in (-0.6, -0.3, 0, 0.3, 0.6))))
for k in (-0.6, -0.3, 0, 0.3, 0.6):
    out.append(text(xk(k), Y0 + 17, f"{k:g}".replace("-", "−"), anchor="middle"))
out.append(text(180, Y0 + 38, f"wave number in the plane {it('k')} (1/nm)", anchor="middle"))
out.append(rotated(16, 150, "energy (meV)"))
for n, (e_n, (color, _)) in enumerate(zip(LEVELS, STYLE), 1):
    dy = 17 if n < 3 else 18
    out.append(text(180, y(e_n) + dy, f"{it('E')}{sub(n)} = {e_n * 1000:.0f}", color, "middle"))

# Right: steps, and bulk GaAs of the same thickness.
bulk = [(xg(sqrt(M_B * V * i / 60 / HB) * L / pi), y(V * i / 60)) for i in range(61)]
out.append(curve(bulk, INK, 1.6, "2 3"))
tops = LEVELS[1:] + [V]
prev = 0
for n, (e_n, top, (color, dash)) in enumerate(zip(LEVELS, tops, STYLE), 1):
    out.append(path(f"M{xg(n - 1):.1f} {y(e_n):.1f}H{xg(n):.1f}V{y(top):.1f}", color, 2.2, dash))
out.append(path("".join(f"M{xg(g):.1f} {Y0}v4" for g in range(4))))
for g in range(4):
    out.append(text(xg(g), Y0 + 17, str(g), anchor="middle"))
out.append(text(500, Y0 + 38, f"states per area and energy, in {it('m')}/πħ²", anchor="middle"))
out.append(rotated(341, 150, "energy (meV)"))
out.append(text(xg(1) + 8, y(0.055), "10 nm of bulk GaAs,"))
out.append(text(xg(1) + 8, y(0.055) + 15, "dotted"))
out.append(text(xg(2) + 8, y(0.17), "well", BLUE))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
