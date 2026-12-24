"""Cluster graphs on three points, and the two series for a gas of hard rods on a line.

Left: the four connected graphs of three labelled points, whose sum gives b3.
Middle and right: hard rods of length a in one dimension, where the exact pressure is
beta p = n / (1 - n a). In the activity zeta the pressure is a * beta p = W(zeta a), with W the
Lambert function; the cluster series sum_l (-l)^(l-1)/l! (zeta a)^l diverges beyond 1/e.
The virial series n + a n^2 + a^2 n^3 + ... converges up to close packing, n a = 1.
Used by content/statistical-mechanics/interacting-systems/cluster-expansion.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/interacting-systems/cluster-graphs-and-series.py
"""
from math import cos, e, factorial, pi, sin
from pathlib import Path

from scipy.special import lambertw

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, Y0, Y1 = 744, 300, 250, 40
L, R, PW = 236, 494, 196        # left edges of the two plots and their width
X_MAX, P_MAX = 0.8, 0.6         # middle plot
D_MAX, Q_MAX = 0.8, 4.0         # right plot


def activity_series(x, order):
    return sum((-k) ** (k - 1) / factorial(k) * x ** k for k in range(1, order + 1))


def virial_series(x, order):
    return sum(x ** k for k in range(1, order + 1))


def poly(f, x_max, y_max, x0, color, dash=""):
    """Curve y = f(x), cut where it leaves the frame."""
    pts = []
    for i in range(81):
        x = i / 80 * x_max
        y = f(x)
        if not 0 <= y <= y_max:
            break
        pts.append(f"{x0 + x / x_max * PW:.1f},{Y0 - y / y_max * (Y0 - Y1):.1f}")
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: the four connected graphs on three labelled points ---
bonds = [(1, 2), (1, 3), (2, 3)]
graphs = [[b for b in bonds if b != missing] for missing in bonds] + [bonds]
for (cx, cy), graph in zip(((48, 82), (132, 82), (48, 190), (132, 190)), graphs):
    at = {k: (cx + 24 * sin(2 * pi * (k - 1) / 3), cy - 24 * cos(2 * pi * (k - 1) / 3)) for k in (1, 2, 3)}
    color, width = (RED, 3) if len(graph) == 3 else (BLUE, 2)
    d = "".join(f"M{at[a][0]:.1f} {at[a][1]:.1f}L{at[b][0]:.1f} {at[b][1]:.1f}" for a, b in graph)
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}"/>')
    for k, (x, y) in at.items():
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>')
        dx, dy = {1: (0, -9), 2: (11, 9), 3: (-11, 9)}[k]
        out.append(text(x + dx, y + dy, k, anchor="middle"))
out.append(text(92, 22, "connected graphs, l = 3", anchor="middle"))
out.append(text(48, 126, "chain", BLUE, "middle"))
out.append(text(132, 126, "chain", BLUE, "middle"))
out.append(text(48, 234, "chain", BLUE, "middle"))
out.append(text(132, 234, "triangle", RED, "middle"))
out.append(text(132, 249, "(irreducible)", RED, "middle"))

# --- Middle and right: axes ---
path = "".join(f"M{x0} {Y1}V{Y0}h{PW}" for x0 in (L, R))
path += "".join(f"M{x0 + i / 4 * PW:.1f} {Y0}v5" for x0 in (L, R) for i in range(5))
path += "".join(f"M{L} {Y0 - i / 3 * (Y0 - Y1):.1f}h-5" for i in range(4))
path += "".join(f"M{R} {Y0 - i / 4 * (Y0 - Y1):.1f}h-5" for i in range(5))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
for i in range(5):
    out.append(text(L + i / 4 * PW, Y0 + 18, f"{i / 4 * X_MAX:g}", anchor="middle"))
    out.append(text(R + i / 4 * PW, Y0 + 18, f"{i / 4 * D_MAX:g}", anchor="middle"))
    out.append(text(R - 8, Y0 - i / 4 * (Y0 - Y1) + 4, f"{i}", anchor="end"))
for i in range(4):
    out.append(text(L - 8, Y0 - i / 3 * (Y0 - Y1) + 4, f"{i / 3 * P_MAX:.1g}", anchor="end"))

xe = L + 1 / e / X_MAX * PW
out.append(f'<path d="M{xe:.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="1 3"/>')
out.append(text(xe, Y1 - 6, "ζa = 1/e", anchor="middle"))
styles = {3: (GREEN, "2 4"), 5: (GREEN, "2 4"), 4: (RED, "7 4"), 6: (RED, "7 4")}
for order in (5, 6):
    out.append(poly(lambda x: activity_series(x, order), X_MAX, P_MAX, L, *styles[order]))
out.append(poly(lambda x: lambertw(x).real, X_MAX, P_MAX, L, INK))
out.append(text(L + 194, Y0 - 182, "exact", anchor="end"))
out.append(text(L + 82, Y0 - 184, "5 terms", GREEN, "end"))
out.append(text(L + 156, Y0 - 30, "6 terms", RED))

for order, color, dash in ((2, GREEN, "2 4"), (6, RED, "7 4")):
    out.append(poly(lambda x: virial_series(x, order), D_MAX, Q_MAX, R, color, dash))
out.append(poly(lambda x: x / (1 - x), D_MAX, Q_MAX, R, INK))
out.append(text(R + 171, Y1 + 28, "exact", anchor="end"))
out.append(text(R + PW + 3, Y0 - 150, "6 terms", RED))
out.append(text(R + PW + 3, Y0 - 71, "2 terms", GREEN))
out.append(text(L + PW / 2, Y0 + 38, "activity ζa", anchor="middle"))
out.append(text(R + PW / 2, Y0 + 38, "density na", anchor="middle"))
out.append(text(L - 40, 22, "pressure βpa"))
out.append(text(R - 30, 22, "pressure βpa"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
