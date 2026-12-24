"""Griffith energy balance for a crack in glass, and the elastic stress ahead of a crack tip.

Left: 4 a gamma_s - pi sigma^2 a^2 / Y with Y = 70 GPa, gamma_s = 1 J/m^2, sigma = 50 MPa.
Right: sigma_yy / sigma = x / sqrt(x^2 - a^2) with x = a + r, and its limit sqrt(a / 2r).
Used by content/continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/griffith-energy-and-tip-stress.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
YM, GS, SIG = 70e9, 1.0, 50e6
AC = 2 * YM * GS / (pi * SIG ** 2) * 1e6  # critical half-length in micrometres


def cost(a):
    return 4 * a * GS  # a in micrometres, energy in microjoule per metre of thickness


def gain(a):
    return -pi * SIG ** 2 * a * a * 1e-6 / YM


def X(a):
    return 62 + 5.8 * a


def Y(u):
    return 165 - u


def U(r):
    return 405 + 230 * r


def V(s):
    return 270 - 37 * s


def line(pts, c, d=""):
    dash = f' stroke-dasharray="{d}"' if d else ""
    return (f'<polyline fill="none" stroke="{c}" stroke-width="2.5"{dash} points="'
            + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')


def sample(f, top):
    grid = [i / 100 for i in range(1, 101)]
    return [(U(r), V(f(r))) for r in grid if f(r) <= top]


al = range(0, 37)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<path fill="none" stroke="{INK}" d="M62 45V285M62 165H310'
     + "".join(f"M{X(a):.0f} 165v5" for a in range(10, 41, 10))
     + "".join(f"M62 {Y(u)}h-5" for u in (-100, -50, 0, 50, 100))
     + "M405 45V270H635" + "".join(f"M{U(r):.0f} 270v5" for r in (0, .5, 1))
     + "".join(f"M405 {V(s)}h-5" for s in range(0, 7, 2)) + '"/>',
     f'<path stroke="{INK}" stroke-dasharray="2 3" d="M{X(AC):.1f} {Y(2 * AC):.1f}V165M405 {V(1)}H635"/>',
     line([(X(a), Y(cost(a))) for a in al if cost(a) <= 118], GREEN, "2 4"),
     line([(X(a), Y(gain(a))) for a in al if gain(a) >= -120], RED, "8 4"),
     line([(X(a), Y(cost(a) + gain(a))) for a in al], BLUE),
     f'<circle cx="{X(AC):.1f}" cy="{Y(2 * AC):.1f}" r="4" fill="{BLUE}"/>',
     line(sample(lambda r: (1 + r) / sqrt(r * (2 + r)), 6.1), BLUE),
     line(sample(lambda r: 1 / sqrt(2 * r), 6.1), RED, "8 4")]
for x, y, c, s in ((20, 28, INK, "energy / thickness (µJ/m)"), (124, 62, GREEN, "surfaces, +"),
                   (76, 262, RED, "elastic, −"), (240, 142, BLUE, "sum"),
                   (380, 28, INK, "stress / applied stress"), (450, 110, BLUE, "elastic solution"),
                   (450, 130, RED, "near-tip form (dashed)")):
    o.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{X(a):.0f}" y="185">{a}</text>' for a in (20, 30, 40))
    + "".join(f'<text x="{U(r):.0f}" y="291">{r:g}</text>' for r in (0, .5, 1))
    + '<text x="186" y="315">half-length of the crack (µm)</text>'
    + '<text x="520" y="315">distance from the tip / a</text></g>')
o.append('<g text-anchor="end">' + "".join(
    f'<text x="53" y="{Y(u) + 4.5}">{str(u).replace("-", "−")}</text>' for u in (-100, -50, 0, 50, 100))
    + "".join(f'<text x="396" y="{V(s) + 4.5}">{s}</text>' for s in range(0, 7, 2)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
