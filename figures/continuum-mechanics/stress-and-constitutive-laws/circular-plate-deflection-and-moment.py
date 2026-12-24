"""Uniformly loaded circular plate, nu = 0.3: deflection of a diameter and radial bending moment.

Clamped edge: w = (1 - s^2)^2, M_r = ((1 + nu) - (3 + nu) s^2) / 16; simply supported edge:
w = (1 - s^2)((5 + nu)/(1 + nu) - s^2), M_r = (3 + nu)(1 - s^2) / 16, with s = r/R,
w in units of q R^4 / 64 D and M_r in units of q R^2.
Used by content/continuum-mechanics/stress-and-constitutive-laws/plate-bending.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/circular-plate-deflection-and-moment.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H, NU = 660, 320, 0.3


def w_cl(s):
    return (1 - s * s) ** 2


def w_ss(s):
    return (1 - s * s) * ((5 + NU) / (1 + NU) - s * s)


def m_cl(s):
    return ((1 + NU) - (3 + NU) * s * s) / 16


def m_ss(s):
    return (3 + NU) * (1 - s * s) / 16


def X(s):
    return 180 + 120 * s


def Y(w):
    return 115 + 34 * w


def U(s):
    return 415 + 215 * s


def V(m):
    return 180 - 600 * m


def line(f, a, b, x, y, c, d=""):
    pts = " ".join(f"{x(a + (b - a) * i / 40):.1f},{y(f(a + (b - a) * i / 40)):.1f}" for i in range(41))
    dash = f' stroke-dasharray="{d}"' if d else ""
    return f'<polyline fill="none" stroke="{c}" stroke-width="2.5"{dash} points="{pts}"/>'


arrows = "".join(f"M{X(i / 4):.0f} 62V98m-4 -8l4 8l4 -8" for i in range(-4, 5))
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<path fill="none" stroke="{INK}" d="M{X(-1)} 62H{X(1)}{arrows}M40 {Y(0)}V{Y(4.4):.0f}'
     + "".join(f"M40 {Y(i)}h-5" for i in range(5))
     + f"M415 50V270M415 {V(0)}H{U(1)}" + "".join(f"M{U(s):.0f} {V(0)}v5" for s in (.5, 1))
     + "".join(f"M415 {V(m):.0f}h-5" for m in (-.1, 0, .1, .2)) + '"/>',
     f'<path stroke="{INK}" stroke-dasharray="2 3" d="M{X(-1)} {Y(0)}H{X(1)}"/>',
     line(w_ss, -1, 1, X, Y, RED, "8 4"), line(w_cl, -1, 1, X, Y, BLUE),
     line(m_ss, 0, 1, U, V, RED, "8 4"), line(m_cl, 0, 1, U, V, BLUE),
     f'<circle cx="{U(1)}" cy="{V(m_cl(1)):.1f}" r="4" fill="{BLUE}"/>',
     f'<circle cx="{U(0)}" cy="{V(m_ss(0)):.1f}" r="4" fill="{RED}"/>']
for x, y, c, s in ((14, 28, INK, "uniform load; deflection × 64D / qR⁴"), (380, 28, INK, "radial moment / qR²"),
                   (156, 176, BLUE, "clamped"), (150, 274, RED, "supported"),
                   (545, 95, RED, "supported"), (490, 240, BLUE, "clamped")):
    o.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')
o.append('<text x="180" y="308" text-anchor="middle">position along a diameter</text>'
         '<text x="522" y="308" text-anchor="middle">distance from the centre, r / R</text>')
o.append('<g text-anchor="end">' + "".join(f'<text x="31" y="{Y(i) + 4.5}">{i}</text>' for i in range(5))
         + "".join(f'<text x="406" y="{V(m) + 4.5:.0f}">{f"{m:g}".replace("-", "−")}</text>'
                   for m in (-.1, 0, .1, .2)) + "</g>")
o.append('<g text-anchor="middle">' + "".join(
    f'<text x="{U(s):.0f}" y="{V(0) + 20}">{s:g}</text>' for s in (.5,))
    + f'<text x="{U(1) + 8}" y="{V(0) + 20}">1</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
