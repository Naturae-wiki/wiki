"""Stress relaxation and creep of the Maxwell, Kelvin-Voigt and standard linear solid models.

Left: stress after a sudden strain; right: strain under a constant stress. Times are in units of
the Maxwell time of each model, stress and strain in units of the long-time elastic values
(Maxwell: of its spring). The standard solid has G_1 = 1.5 G_inf, as in the example of the page.
Used by content/continuum-mechanics/stress-and-constitutive-laws/viscoelasticity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/creep-and-relaxation-models.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, R, TMAX = 660, 330, 1.5, 6.0
TC = 1 + R  # creep time of the standard solid, in units of its Maxwell time
MAX = (RED, "8 4")
KV = (GREEN, "2 4")
SLS = (BLUE, "")
LEFT = [(MAX, lambda t: exp(-t)), (KV, lambda t: 1.0), (SLS, lambda t: 1 + R * exp(-t))]
RIGHT = [(MAX, lambda t: 1 + t), (KV, lambda t: 1 - exp(-t)),
         (SLS, lambda t: 1 - R / (1 + R) * exp(-t / TC))]


def Y(v):
    return 270 - 80 * v


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for x0, curves, title in ((50, LEFT, "stress, strain held"), (375, RIGHT, "strain, stress held")):
    def X(t):
        return x0 + 42 * t
    o.append(f'<path fill="none" stroke="{INK}" d="M{x0} 50V270H{X(TMAX):.0f}'
             + "".join(f"M{X(t):.0f} 270v5" for t in range(0, 7, 2))
             + "".join(f"M{x0} {Y(v):.0f}h-5" for v in (0, 1, 2)) + '"/>')
    for (c, d), f in curves:
        pts = " ".join(f"{X(.1 * i):.1f},{Y(f(.1 * i)):.1f}" for i in range(61) if f(.1 * i) <= 2.7)
        if f(0) > 0:
            pts = f"{x0},270 " + pts  # the jump at t = 0
        dash = f' stroke-dasharray="{d}"' if d else ""
        o.append(f'<polyline fill="none" points="{pts}" stroke="{c}" stroke-width="2.5"{dash}/>')
    o.append(f'<text x="{x0 - 5}" y="28">{title}</text><g text-anchor="middle">'
             + "".join(f'<text x="{X(t):.0f}" y="291">{t}</text>' for t in range(0, 7, 2))
             + f'<text x="{X(3):.0f}" y="315">time / Maxwell time</text></g><g text-anchor="end">'
             + "".join(f'<text x="{x0 - 9}" y="{Y(v) + 4.5:.0f}">{v}</text>' for v in (0, 1, 2)) + "</g>")
for x, y, c, s in ((115, 120, BLUE, "standard solid"), (210, 209, GREEN, "Kelvin-Voigt"),
                   (150, 250, RED, "Maxwell"), (460, 100, RED, "Maxwell"),
                   (485, 180, GREEN, "Kelvin-Voigt"), (485, 236, BLUE, "standard solid")):
    o.append(f'<text x="{x}" y="{y}" fill="{c}">{s}</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
